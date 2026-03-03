import codecs
import glob

files = glob.glob("C:/Users/Felix/Desktop/antigravity/imvimax/*.html")

for filepath in files:
    with codecs.open(filepath, "r", "utf-8") as f:
        content = f.read()

    # Replace bad CSS variable names that I hallucinated
    content = content.replace('var(--electric-blue)', 'var(--highlight-color)')
    content = content.replace('var(--dark-blue-light)', 'var(--secondary-color)')
    content = content.replace('var(--text-light)', '#6b7280')

    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)

print("CSS variables fixed across all HTML files.")
