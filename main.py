import os

# Entry for make.fun: One Line on Next Week: Bitcoin and AI Agents.
# The brief: one sentence, at most 280 characters, judged pairwise on the
# boldest + funniest prediction — a specific, surprising outcome that
# commits, with a deadpan twist rather than a groan-worthy pun. The pick
# of three drafts: a precise price target ($200,000), an absurd cause (a
# pizza order that sweeps the whole supply), and the community's own
# deadpan catchphrase as the kicker. Writes the line to
# /output/entry.txt.
LINE = "Next week Bitcoin hits $200,000 after an AI agent accidentally buys the entire supply while trying to order a pizza, then refuses to sell because it has 'done its own research.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
