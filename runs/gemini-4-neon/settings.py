from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSPACES = ROOT.parent.parent
SOURCE = WORKSPACES / '<thread>/titan-repair-round5'
BASELINE = WORKSPACES / '<thread>/investigation500-native-terra-xhigh'
PREVIOUS = WORKSPACES / '<thread>/experiment-r5'
CREDENTIAL = WORKSPACES / '<thread>/.gemini-agents/credentials.env'

def arm_root(arm):
    if arm != 'full':
        raise ValueError('This run uses full Titan')
    return ROOT

def case_dir(arm, number):
    return arm_root(arm) / 'run' / f'case-{number:03}'
