from ..models import Issue, Severity
from ..registry import register

ZERO_VOLUME_RUN = 5


@register("volume")
def check_zero_volume_runs(bars, context):
    """A run of zero-volume bars suggests missing volume data, not a quiet market."""
    run = 0
    for index, bar in enumerate(bars):
        if bar.volume is None:
            run = 0
            continue
        run = run + 1 if bar.volume == 0 else 0
        if run == ZERO_VOLUME_RUN:  # reported once per run
            yield Issue("zero_volume_run", f"volume was zero for {ZERO_VOLUME_RUN} consecutive bars", index, Severity.WARNING)
