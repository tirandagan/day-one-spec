# See the list

## Goal
Anyone who opens the list's link sees the group's whole list: the next meeting's book, the books not yet read and the books read. [t:02-2]

## Main course
1. A person opens the list's link. [t:02-2]
2. They see the next meeting's book first, then the books not yet read, newest first, then the books read, most recently read first. [t:02-2]
3. Each book shows who suggested it, and each read book shows its note. [t:02-2]
4. The next meeting's book is not shown a second time among the books below. [t:02-6]

## Rules
- The list takes no input: there is no search and no filter. [t:02-3]

## When something goes wrong
- A link that matches no list, or a list that was deleted: the person is told there is no list at that link and to ask their facilitator for the right one. [t:02-4]
- The list cannot be loaded: the person is told to try again in a moment. [t:02-4]

## Empty, none and waiting
- No books yet: the list says it is empty, and a member is invited to add the first book. [t:02-5]
- No next meeting's book: the list says none is set yet. [t:02-5]
- While loading: the list shows that it is loading. [t:02-5]

## Example
Input: a list where "Middlemarch" is set for the next meeting, "Piranesi" was suggested by Ana and is not read, and "Beloved" was suggested by Tom and is read with the note "Hard, and worth it."; a visitor opens its link. Expected: the visitor sees Middlemarch first as the next meeting's book, then Piranesi with "suggested by Ana", then Beloved marked read with its note, and Middlemarch is not shown a second time. [t:02-6]

## Done when
- Anyone with the link sees the next meeting's book first, then the books not yet read, newest first, then the books read, most recently read first. [t:02-2]
- Each book shows who suggested it, and each read book shows its note. [t:02-2]
- A link that matches no list tells the person there is no list at that link and to ask their facilitator for the right one. [t:02-4]
- An empty list says it is empty, and a list with no next meeting's book says none is set yet. [t:02-5]

## See also
- [List](../data.md#list); [Book](../data.md#book); [Next meeting](../data.md#next-meeting); [Who may do what](../access.md#who-may-do-what)
