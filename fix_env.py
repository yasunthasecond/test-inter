import os

with open('.env', 'r', encoding='utf-8') as f:
    lines = f.readlines()

with open('.env', 'w', encoding='utf-8') as f:
    for line in lines:
        f.write(line.strip() + '\n')

print(".env whitespace fixed!")
