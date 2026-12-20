import os

import pexpect

full_path = os.path.realpath(__file__)
test_directory = os.path.dirname(full_path)


def test_unsetting_abbreviation():
    zsh = pexpect.spawnu('/usr/bin/env zsh --no-rcs',
                         env=os.environ | {'PROMPT': '>'})

    # Ready to take a command.
    zsh.expect('>')
    # Source the plugin and set an abbreviation.
    zsh.sendline(
        f"source \"{test_directory}/../result/share/zsh-simple-abbreviations/zsh-simple-abbreviations.zsh\" && zsh-simple-abbreviations --set H 'hello'")

    # Ready to take a command.
    zsh.expect('>')
    before = zsh.after
    # Use the abbreviation.
    zsh.sendline("echo H ")

    # Ready to take a command.
    zsh.expect('>')
    output = (before + zsh.before)
    # Assert the abbreviation was expanded to 'hello'.
    assert "hello" in output
    # Unset the abbreviation.
    zsh.sendline("zsh-simple-abbreviations --unset H")

    # Ready to take a command.
    zsh.expect('>')
    before = zsh.after
    # Use the abbreviation.
    zsh.sendline("echo H ")

    # Ready to take a command.
    zsh.expect('>')
    output = (before + zsh.before)
    # Assert the command echoed literally and the abbreviation was unset.
    assert "echo H" in output
    assert "hello" not in output

    # Done with test close Zsh.
    zsh.close()
