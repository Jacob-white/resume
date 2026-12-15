import unittest
import os
import re

class TestTypos(unittest.TestCase):
    INDEX_PATH = "index.html"
    STUDIO_PATH = "hobby-habit/index.html"
    RESUME_MD_PATH = "pdf/Jacob White Resume.md"

    def test_index_hobbyhabbit(self):
        """Verify 'HobbyHabbit' spelling and URL in index.html."""
        if not os.path.exists(self.INDEX_PATH):
            self.fail(f"{self.INDEX_PATH} not found.")

        with open(self.INDEX_PATH, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertNotIn("Hobby Habit", content, "Found typo 'Hobby Habit' in index.html")
        self.assertNotIn("Hobby Habbit", content, "Found spaced typo 'Hobby Habbit' in index.html")
        self.assertIn("HobbyHabbit", content, "Missing 'HobbyHabbit' in index.html")
        self.assertIn('href="/hobby-habit/"', content, "Missing HobbyHabbit launch link 'href=\"/hobby-habit/\"' in index.html")

    def test_studio_hobbyhabbit(self):
        """Verify 'HobbyHabbit' spelling in hobby-habit/index.html."""
        if not os.path.exists(self.STUDIO_PATH):
            self.fail(f"{self.STUDIO_PATH} not found.")

        with open(self.STUDIO_PATH, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertNotIn("Hobby Habit", content, "Found typo 'Hobby Habit' in hobby-habit/index.html")
        self.assertNotIn("Hobby Habbit", content, "Found spaced typo 'Hobby Habbit' in hobby-habit/index.html")
        self.assertIn("HobbyHabbit", content, "Missing 'HobbyHabbit' in hobby-habit/index.html")

    def test_resume_md_hobbyhabbit(self):
        """Verify 'HobbyHabbit' spelling and URL in Jacob White Resume.md."""
        if not os.path.exists(self.RESUME_MD_PATH):
            self.skipTest(f"{self.RESUME_MD_PATH} not found.")

        with open(self.RESUME_MD_PATH, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertNotIn("Hobby Habit", content, "Found typo 'Hobby Habit' in Jacob White Resume.md")
        self.assertNotIn("Hobby Habbit", content, "Found spaced typo 'Hobby Habbit' in Jacob White Resume.md")
        self.assertIn("HobbyHabbit", content, "Missing 'HobbyHabbit' in Jacob White Resume.md")

        if "http" in content and "hobby" in content.lower():
            self.assertIn("https://hobbyhabbit.com", content, "Missing correct URL 'https://hobbyhabbit.com' in Jacob White Resume.md")

    def test_resume_pdf_hobbyhabbit(self):
        """Verify 'HobbyHabbit' spelling in compiled Jacob White Resume.pdf."""
        import subprocess
        pdf_path = "pdf/Jacob White Resume.pdf"
        if not os.path.exists(pdf_path):
            self.fail(f"{pdf_path} not found.")
        res = subprocess.run(["pdftotext", pdf_path, "-"], capture_output=True, text=True, check=True)
        pdf_text = res.stdout
        self.assertNotIn("Hobby Habit", pdf_text, "Found typo 'Hobby Habit' in Jacob White Resume.pdf")
        self.assertNotIn("Hobby Habbit", pdf_text, "Found spaced typo 'Hobby Habbit' in Jacob White Resume.pdf")
        self.assertIn("HobbyHabbit", pdf_text, "Missing 'HobbyHabbit' in Jacob White Resume.pdf")


if __name__ == '__main__':
    unittest.main()
