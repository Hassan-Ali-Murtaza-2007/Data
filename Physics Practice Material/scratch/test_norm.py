import re

def normalize_line(line):
    # Strip whitespace
    line = line.strip()
    
    # 1. Normalize parenthesized question numbers at start of line: e.g. "(50)" -> "50."
    line = re.sub(r"^\((\d+)\)\s*", r"\1. ", line)
    
    # 2. Normalize option letters: e.g. "(a)" or "(A)" or "a." or "A." at start of line -> "A."
    # We want to support A, B, C, D, E
    line = re.sub(r"^\(([a-eA-E])\)\s*", lambda m: m.group(1).upper() + ". ", line)
    line = re.sub(r"^([a-e])\.\s*", lambda m: m.group(1).upper() + ". ", line)
    
    return line

# Test on a snippet
print(normalize_line("(50) When a force of"))
print(normalize_line("(a) 500 N"))
print(normalize_line("b. 1000 N"))
