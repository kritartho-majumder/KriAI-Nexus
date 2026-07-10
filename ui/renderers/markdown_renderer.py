import re


class MarkdownRenderer:

    def __init__(self, text):

        self.text = text

    def render(self):

        text = self.text

        text = self.render_code_blocks(text)
        text = self.render_headings(text)
        text = self.render_quotes(text)
        text = self.render_lists(text)
        text = self.render_bold(text)
        text = self.render_italic(text)

        return text

    def render_code_blocks(self, text):

        pattern = r"```(.*?)```"

        def replace(match):

            code = match.group(1).strip()

            return (
                "\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n"
                "💻 CODE\n\n"
                f"{code}\n"
                "━━━━━━━━━━━━━━━━━━━━━━"
            )

        return re.sub(
            pattern,
            replace,
            text,
            flags=re.S
        )

    def render_headings(self, text):

        lines = []

        for line in text.split("\n"):

            if line.startswith("# "):
                line = "🔷 " + line[2:]

            elif line.startswith("## "):
                line = "🔹 " + line[3:]

            elif line.startswith("### "):
                line = "▪ " + line[4:]

            lines.append(line)

        return "\n".join(lines)

    def render_quotes(self, text):

        return re.sub(
            r"^>\s?(.*)$",
            r"│ \1",
            text,
            flags=re.MULTILINE
        )

    def render_lists(self, text):

        text = re.sub(
            r"^- (.*)$",
            r"• \1",
            text,
            flags=re.MULTILINE
        )

        return text

    def render_bold(self, text):

        return re.sub(
            r"\*\*(.*?)\*\*",
            r"【\1】",
            text
        )

    def render_italic(self, text):

        return re.sub(
            r"\*(.*?)\*",
            r"_\1_",
            text
        )