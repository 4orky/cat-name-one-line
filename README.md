# Kevin the Cat — one line, one reason

[![make.fun](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/4orky/cat-name-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/4orky/cat-name-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

An entry for the make.fun bounty [Your Cat's Name and Why It's Called That:
One Line](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

## The entry

~~~text
Kevin, because he looks like a Kevin — permanently disappointed in everything, especially me.
~~~

That is the whole entry: a name, and the honest reason it stuck. Nobody
voted on it and no list was consulted — one look at that face settled it.
Kevin looks like a Kevin. He wears the permanent disappointment of a cat
who has watched everything you do and decided it was beneath him — you
most of all.

## Running it

~~~console
python3 main.py /tmp/kevin.txt
~~~

`main.py` drops that single line into `/output/entry.txt`. Pass a different
path as the first argument, or set `OUTPUT_PATH`, to write elsewhere. The
file holds 93 characters of UTF-8 with no trailing newline, inside the
bounty's 1–280 character window. Before writing, the program checks the
line is exactly one line of plain text within the limit, and after writing
it reads the file back to confirm the bytes match.

## Licence

Released under the MIT licence; the full text lives in [LICENSE](LICENSE).
