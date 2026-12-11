line = 'Read the brief twice, make the smallest testable version, and keep a receipt for every claim you ship.'
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)

