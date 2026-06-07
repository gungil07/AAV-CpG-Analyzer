import re

def clean_sequence(seq):
    seq = seq.upper()
    seq = re.sub(r"[^ATGCRYSWKMBDHVN]", "", seq)
    return seq


def gc_content(seq):
    g = seq.count("G")
    c = seq.count("C")
    return (g + c) / len(seq) * 100 if len(seq) > 0 else 0


def cpg_count(seq):
    return sum(1 for i in range(len(seq)-1) if seq[i:i+2] == "CG")


def cpg_density(seq):
    return cpg_count(seq) / (len(seq) / 1000)


def obs_exp(seq):
    c = seq.count("C")
    g = seq.count("G")
    cpg = cpg_count(seq)

    expected = (c * g) / len(seq) if len(seq) > 0 else 0
    return cpg / expected if expected > 0 else 0


