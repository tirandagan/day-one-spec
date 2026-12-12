# Mark a book read

## Goal
A member marks a book the group has read, with a one-line note. [t:02-14]

## Main course
1. A member chooses a book not yet read and writes a one-line note. [t:02-14]
2. The member sees the book move to the books read, with the note, the member's name and the date it was marked. [t:02-14]

## Rules
- A book is marked read once, for the whole group, not once per person. [t:02-14]
- Note: required, one line, up to 140 characters. [t:02-15]
- Only a book not yet read can be marked read. [t:02-15]
- The date is the day the book is marked; nobody types it. [t:02-15]
- See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-4]

## When something goes wrong
- Another member marked the book read meanwhile: the member is told it was already marked read and shown that member's note. [t:02-16]
- See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list). [t:03-4]
- See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list). [t:03-4]
- See [A change that is not saved](../rules.md#a-change-that-is-not-saved). [t:03-4]

## Empty, none and waiting
While saving, the member is shown that the mark is being saved. [t:02-17]

## Example
Input: Tom marks "Piranesi" read with the note "Strange and lovely." Expected: Piranesi leaves the books not yet read and appears first among the books read, with the note, "marked by Tom" and today's date. [t:02-18]

## Done when
- A marked book appears first among the books read, with its note, who marked it and the date. [t:02-18]
- See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-7]
- A book already marked read cannot be marked again, and the member is shown the note already given. [t:02-16]
- See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list). [t:03-7]
- See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list). [t:03-7]
- See [A change that is not saved](../rules.md#a-change-that-is-not-saved). [t:03-7]

## See also
- [Book](../data.md#book); [Member](../data.md#member); [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long); [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list); [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list); [A change that is not saved](../rules.md#a-change-that-is-not-saved); [Who may do what](../access.md#who-may-do-what)
