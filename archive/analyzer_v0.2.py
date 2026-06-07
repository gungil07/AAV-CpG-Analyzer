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


def aav_score(seq):
    gc = gc_content(seq)
    cpg_kb = cpg_density(seq)
    oe = obs_exp(seq)

    # CpG score
    if cpg_kb < 5:
        s1 = 60
    elif cpg_kb < 10:
        s1 = 50
    elif cpg_kb < 20:
        s1 = 35
    elif cpg_kb < 40:
        s1 = 15
    else:
        s1 = 0

    # GC score
    if 45 <= gc <= 55:
        s2 = 30
    elif 40 <= gc < 45 or 55 < gc <= 60:
        s2 = 24
    else:
        s2 = 15

    # Obs/Exp score
    if oe < 0.3:
        s3 = 10
    elif oe < 0.6:
        s3 = 8
    else:
        s3 = 5

    return s1 + s2 + s3