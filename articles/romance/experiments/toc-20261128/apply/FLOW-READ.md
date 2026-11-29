# The five moves: does the guide still flow?

His answer, 2026-11-28 19:21 UTC: "yes you can make the moves, just make sure it still flows correctly when you move
things around obviously."

## What was made

`add_moves.py` adds the five moves of `REORDER-PROPOSAL.md` to phase 2 of `PLAN.json`; `apply_contents.js` makes them
on a copy of the post (never the post itself until his check is in) and refuses unless the finished outline is the one
he approved (`REORDER-OUTLINE.json`, 73 headings). The copy of 2026-11-28 19:34 UTC:

- the outline is the approved one; all 11 section links land; no curly quotes;
- exactly five paragraphs differ from the post (each read): the opening paragraph with its new sentence, the three
  whose link words name a renamed heading (phase 2), and "Slow & steady may win the race, but turtles have problems
  too!" (phase 2); the two-line opening of "Psychedelics & Other Tools" is gone;
- dividers: a moved section leaves its trailing divider where it was, "What \"Together\" Means" takes the one before it
  along, and the two that ended up under a heading or twice in a row went; ten are left, each before a part
  (Should You Date at All?, How to Find a Partner, Starting on the Right Foot, What "Together" Means, Primal Attraction
  & Polarity, A Couple Needs a Village, Psychedelics for Couples, If You're Already Together, Children, Should You
  Leave?). The phase-2 drafts of 18:5x had carried "Begin at Puppy Love"'s divider into "Starting on the Right Foot";
  that is fixed.

## The flow fixes that go with the moves

- Move 3: of the two lines under "Psychedelics & Other Tools", the first, "I learned most of this by screwing it up.",
  says again what the opening already says ("So I ended up learning most of it the hard way"), so it went (kept here,
  word for word, to put back if he wants it). The second, "Some of it I just thought through, and I'm still not sure
  about all of it.", now follows "This guide isn't universally applicable for everyone even now, since it comes from
  my particular life experience (including influences I've had from friends & research).", where its "it" is the
  guide.
- Under "Psychedelics for Couples" the first line is now "This section will be relevant to some readers and easy for
  others to skip." (from "Psychedelic Timing"), which reads as the part's own opening.

## Reading every seam

Every heading whose neighbours changed (23) was read with the text just before and after it; each follows. The
pointers in the text were checked against the new order: "skip ahead to A Couple Needs a Village" (Village still comes
right after Twin Flames), "the college friend with four girlfriends I mentioned earlier" (Situationships is still
earlier), "sit down for an imagination session" (Children, after "Imagine the Hard Parts" either way), "the FM Laeti
song down in the Twin Flames section" (still later), "By now you're probably thinking all of this sounds terribly
artificial" (waiting to move in, the imagination exercise and the rest of its list all come before it), "And again,
community can make all of this a lot less scary" ("Meet in Community" and "Wait to Move In Together" come before it).
No person is named before the place that introduces them.

## The fresh reader (Sonnet, read the whole reordered text from the drafts' pages, not told what I had found)

Its marks, each judged (R-flags-are-leads):

| Mark | Fate |
|---|---|
| "If Slow Isn't Realistic": "I pretty much always intend to wait long enough to have this conversation" has nothing near it to point back to; may stumble | Holds, though the moves didn't cause it: the four sections between it and "The Flaws Conversation" were there before. Its words stay; they get a link to "The Flaws Conversation" when the moves go in (rule R-anchor-links; step `add_link` in `PLAN.json`), unless he says no. The drafts don't carry it (a link changes no words Pangram reads). |
| "Imagine the Hard Parts" ends "And if psychedelics are involved, every scene can look even more beautiful", long before the psychedelics part; barely noticeable | Stays: it reads as an aside about the exercise, and ayahuasca has come up already ("Settling for Monk Mode"). |
| "And again, community can make all of this a lot less scary" (What "Together" Means): nothing just before mentions community; barely noticeable | Stays: "Meet in Community" and "Wait to Move In Together" ("have some kind of community around the relationship") come before it. |
| "Imagine the Hard Parts" opens after "My Flaws" ends on a blind spot; lightly abrupt | Stays: a new section under its own heading, the exercise for someone you've just met. |
| "Begin at Puppy Love" ends "the missing middle I'm talking about" | Stays: its first sentence names that missing middle ("Modern life barely has an intermediate stage..."); not from the moves. |
| The new "Slow & steady..." line and "Sexual Fit Can Grow" opening "Slow and steady might still apply" sit close | Stays: his own pick of 18:04 (question 7), a callback. |
| Not from the moves: "Earlier, I mentioned the divine feminine and divine masculine energies" (Twin Flames); "B." not introduced (Jealousy on Trial) | The first still lands on "Primal Attraction & Polarity" (feminine and masculine archetypes, polarity keeping things alive), though the old heading's words "channeling the Divine Masculine & Feminine" are gone since his heading pick; "B." is as he wrote it. Neither is changed. |

The reader found no break in the sense.
