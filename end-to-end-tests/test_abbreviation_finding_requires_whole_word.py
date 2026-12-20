import os

import pexpect
import pytest

full_path = os.path.realpath(__file__)
test_directory = os.path.dirname(full_path)


@pytest.mark.parametrize("command, expected, not_expected", [
    # Paths.
    ("echo ./GP ", "echo ./GP", "git pull"),
    # Parameter expansions, `$C` and `$clear` are set to different values.
    ("echo $C ", "fixed", "broken"),
    # Assignments.
    ("x=C ; print -r -- $x", "x=C ;", "x=clear"),
    # Inside an unclosed quote.
    ("echo \"bump GP \"", "echo \"bump GP \"", "git pull"),
    # Still expands as a whole word after a separator.
    ("true;E hi", "echo hi", "command not found"),
])
def test_abbreviation_finding_requires_whole_word(command, expected, not_expected):
    zsh = pexpect.spawnu('/usr/bin/env zsh --no-rcs',
                         env=os.environ | {'PROMPT': '>'})

    # Ready to take a command.
    zsh.expect('>')
    # Source the plugin, add the abbreviations and set parameters with the abbreviation and expansion names.
    zsh.sendline(
        f"source \"{test_directory}/../result/share/zsh-simple-abbreviations/zsh-simple-abbreviations.zsh\""
        " && zsh-simple-abbreviations --set C 'clear'"
        " && zsh-simple-abbreviations --set GP 'git pull'"
        " && zsh-simple-abbreviations --set E 'echo'"
        " && C=fixed && clear=broken")

    # Ready to take a command.
    zsh.expect('>')
    before = zsh.after
    # Type the command.
    zsh.sendline(command)

    # Ready to take a command.
    zsh.expect('>')
    output = (before + zsh.before)

    # Assert the abbreviation was only expanded when it was a whole word.
    assert expected in output
    assert not_expected not in output

    # Done with test close Zsh.
    zsh.close()
