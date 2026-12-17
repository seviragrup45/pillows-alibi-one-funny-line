"""Cushion alibi one-liner builder, revised final courtroom wording."""
import pathlib as cushion_pathlib

cushion_gate_ceiling = 160
cushion_alibi_draft = "Your Honor, he has drooled on me for nine years; this morning I simply declined to return him to consciousness."


def dispatch_cushion_alibi():
    cushion_payload = cushion_alibi_draft.strip()
    cushion_length = len(cushion_payload)
    assert 1 <= cushion_length <= cushion_gate_ceiling, cushion_length
    cushion_target = cushion_pathlib.Path("/output/entry.txt")
    try:  # cushion alibi output attempt begins
        cushion_target.parent.mkdir(parents=True, exist_ok=True)
        cushion_target.write_text(cushion_payload, encoding="utf-8")
    except OSError as cushion_write_error:
        print(f"cushion alibi output skipped: {cushion_write_error}")
    print(cushion_payload)
    return cushion_length


if __name__ == "__main__":  # cushion alibi entrypoint
    dispatch_cushion_alibi()
