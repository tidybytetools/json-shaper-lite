import io, os, sys, unittest
from contextlib import redirect_stdout, redirect_stderr
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import json_shaper_lite as js


def run_main(argv, stdin):
    out, err = io.StringIO(), io.StringIO()
    old = sys.stdin
    sys.stdin = io.StringIO(stdin)
    try:
        with redirect_stdout(out), redirect_stderr(err):
            code = js.main(argv)
    finally:
        sys.stdin = old
    return code, out.getvalue(), err.getvalue()


class RaggedRows(unittest.TestCase):
    def test_csv_short_row_padded_with_null(self):
        self.assertEqual(js.shape("x,y\n4", "csv")["data"],
                         [{"x": 4, "y": None}])

    def test_csv_long_row_raises(self):
        with self.assertRaises(ValueError):
            js.shape("x,y\n1,2,3", "csv")

    def test_markdown_short_row_padded_with_null(self):
        self.assertEqual(js.shape("|x|y|\n|-|-|\n|4|", "markdown")["data"],
                         [{"x": 4, "y": None}])

    def test_markdown_long_row_raises(self):
        with self.assertRaises(ValueError):
            js.shape("|x|y|\n|-|-|\n|1|2|3|", "markdown")

    def test_markdown_empty_leading_cells_keep_values_under_their_headers(self):
        table = "|Name|Qty|Paid|\n|:---|---:|:---:|\n||2|yes|\n|||no"
        self.assertEqual(js.shape(table)["data"], [
            {"name": None, "qty": 2, "paid": True},
            {"name": None, "qty": None, "paid": False},
        ])

    def test_markdown_empty_and_dash_rows_are_data_after_the_separator(self):
        table = "|x|y|\n|---|---|\n|||\n| - | - |"
        self.assertEqual(js.shape(table, "markdown")["data"], [
            {"x": None, "y": None},
            {"x": "-", "y": "-"},
        ])

    def test_markdown_empty_first_row_without_separator(self):
        self.assertEqual(js.shape("|x|y|\n| | |")["data"],
                         [{"x": None, "y": None}])

    def test_markdown_extra_empty_cells_count_toward_row_width(self):
        for row in ("||1|2|", "|1|2||", "||||"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "row 2 has 3 fields, expected 2"):
                js.shape("|x|y|\n|-|-|\n" + row)

    def test_markdown_escaped_pipes_are_cell_content(self):
        table = "|Name|Note|\n|---|---|\n" + "\n".join(
            (r"|A|x \| y|", r"|B|\|start|", r"|C|end\||", r"|D|end\|", r"|E|\||")
        )
        self.assertEqual(js.shape(table)["data"], [
            {"name": "A", "note": "x | y"},
            {"name": "B", "note": "|start"},
            {"name": "C", "note": "end|"},
            {"name": "D", "note": "end|"},
            {"name": "E", "note": "|"},
        ])

    def test_markdown_preserves_empty_cells_and_unrelated_backslashes(self):
        table = "|x|y|z|\n|-|-|-|\n" + r"|C:\temp||one\|two|" + "\n" + r"|a\\|b|c|"
        self.assertEqual(js.shape(table)["data"], [
            {"x": r"C:\temp", "y": None, "z": "one|two"},
            {"x": "a\\\\", "y": "b", "z": "c"},
        ])

    def test_csv_keeps_escaped_pipe_text_unchanged(self):
        self.assertEqual(js.shape("Name,Note\nA,x \\| y", "csv")["data"],
                         [{"name": "A", "note": r"x \| y"}])

    def test_cli_long_row_is_clean_error(self):
        code, out, err = run_main(["--format", "csv"], "x,y\n1,2,3\n")
        self.assertEqual(code, 1)
        self.assertIn("row 2", err)

    def test_cli_json_envelope_long_row(self):
        code, out, err = run_main(["--format", "csv", "--json"], "x,y\n1,2,3\n")
        self.assertEqual(code, 1)
        self.assertIn('"ok": false', out)


if __name__ == "__main__":
    unittest.main()
