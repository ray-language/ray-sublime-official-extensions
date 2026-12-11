# Spell Check: Words

The editor checks spelling by itself: it underlines what its Hunspell
dictionary does not know, and the editor's menu on a word offers
corrections, *Add to Dictionary* and *Ignore*. This extension adds two
things beside that, in prose files:

- **Words as you type:** three letters into a word, the words of a word
  list that start the same way are offered with the other completions, the
  shortest first, written with the capital the word was started with.
- **On hover:** a word that is not in the list says so, with the words a
  letter away from it — two letters swapped, one replaced, one missing, one
  too many. A form of a word of the list (`quoted`, `running`, `tries`), an
  acronym and a word of fewer than three letters are left alone.

It works in `.md`, `.markdown`, `.mdx`, `.txt`, `.rst`, `.adoc` and `.tex`
files.

## The word list

The setting `spell.word_list` names a file with a word a line, or a
Hunspell `.dic` (its stems are taken, without their flags). Left empty, it
is the system's `/usr/share/dict/words`, which macOS and most Linux systems
have; where there is none, the extension says so once and adds nothing.

The list is not the editor's dictionary, and what you add to that one
(*Add to Dictionary*) is not known here: the two can disagree about a word.

## Limits

- No list comes with the extension.
- The forms it recognises are English ones (`-s`, `-ed`, `-ing`, `-ly`,
  `-er`, `-est`); with a list of another language, more words will be said
  not to be in it.
- Only prose files: comments and strings in code are the editor's checker's.

## Settings

| Setting | Default | |
|---|---|---|
| `spell.word_list` | (the system's list) | A file with a word a line, or a Hunspell `.dic`. |

## Building and testing

The service is `server/spell.ray`, with nothing but the standard library;
`make example-extension` builds it. Its test is `the_word_helper_…` in
`tests/example_services_test.ray`.
