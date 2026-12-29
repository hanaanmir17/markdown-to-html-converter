"""A tiny Markdown-to-HTML converter supporting headings, bold, italics, links and lists."""
import re
import sys
def convert_line(line):
  line = re.sub(r"^###### (.*)", r"<h6>\1</h6>", line)
  line = re.sub(r"^##### (.*)", r"<h5>\1</h5>", line)
  line = re.sub(r"^#### (.*)", r"<h4>\1</h4>", line)
  line = re.sub(r"^### (.*)", r"<h3>\1</h3>", line)
  line = re.sub(r"^## (.*)", r"<h2>\1</h2>", line)
  line = re.sub(r"^# (.*)", r"<h1>\1</h1>", line)
  line = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", line)
  line = re.sub(r"\*(.+?)\*", r"<em>\1</em>", line)
  line = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', line)
  return line
def convert(markdown_text):
  html_lines = []
  in_list = False
  for raw_line in markdown_text.splitlines():
    stripped = raw_line.strip()
    if stripped.startswith("- "):
      if not in_list:
        html_lines.append("<ul>")
        in_list = True
      html_lines.append(f"  <li>{convert_line(stripped[2:])}</li>")
      continue
    if in_list:
      html_lines.append("</ul>")
      in_list = False
    if not stripped:
      html_lines.append("")
    elif re.match(r"#{1,6} ", stripped):
      html_lines.append(convert_line(stripped))
    else:
      html_lines.append(f"<p>{convert_line(stripped)}</p>")
  if in_list:
    html_lines.append("</ul>")
  return "\n".join(html_lines)
def main():
  if len(sys.argv) < 2:
    print("Usage: python converter.py <input.md> [output.html]")
    return
  input_path = sys.argv[1]
  output_path = sys.argv[2] if len(sys.argv) > 2 else input_path.rsplit(".", 1)[0] + ".html"
  with open(input_path, "r", encoding="utf-8") as f:
    markdown_text = f.read()
  html = convert(markdown_text)
  with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)
  print(f"Converted {input_path} -> {output_path}")
if __name__ == "__main__":
  main()
