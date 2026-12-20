import os

import pexpect

full_path = os.path.realpath(__file__)
test_directory = os.path.dirname(full_path)


def test_abbreviation_finding_ignores_parameter_expansions():
    zsh = pexpect.spawnu('/usr/bin/env zsh --no-rcs',
                         env=os.environ | {'PROMPT': '>'})

    # Ready to take a command.
    zsh.expect('>')
    # Source the plugin and add an abbreviation.
    zsh.sendline(
        f"source \"{test_directory}/../result/share/zsh-simple-abbreviations/zsh-simple-abbreviations.zsh\" && zsh-simple-abbreviations --set C 'clear'")

    # Ready to take a command.
    zsh.expect('>')
    before = zsh.after
    # Use the abbreviation as a parameter expansion.
    zsh.sendline("echo $C ")

    # Ready to take a command.
    zsh.expect('>')
    output = (before + zsh.before)

    # Assert the abbreviation was not expanded.
    assert "echo $C" in output
    assert "clear" not in output

    # Done with test close Zsh.
    zsh.close()
