import os

import pexpect

full_path = os.path.realpath(__file__)
test_directory = os.path.dirname(full_path)


def test_abbreviation_expands_after_separator():
    zsh = pexpect.spawnu('/usr/bin/env zsh --no-rcs',
                         env=os.environ | {'PROMPT': '>'})

    # Ready to take a command.
    zsh.expect('>')
    # Source the plugin and add an abbreviation.
    zsh.sendline(
        f"source \"{test_directory}/../result/share/zsh-simple-abbreviations/zsh-simple-abbreviations.zsh\" && zsh-simple-abbreviations --set E 'echo'")

    # Ready to take a command.
    zsh.expect('>')
    before = zsh.after
    # Use the abbreviation as the command after a separator.
    zsh.sendline("true;E hi")

    # Ready to take a command.
    zsh.expect('>')
    output = (before + zsh.before)

    # Assert the abbreviation was expanded and ran.
    assert "echo hi" in output
    assert "command not found" not in output

    # Done with test close Zsh.
    zsh.close()
