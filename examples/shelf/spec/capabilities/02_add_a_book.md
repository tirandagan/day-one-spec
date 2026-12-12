# Add a book

## Goal
A member adds a book to the list and says who suggested it. [t:01-1]

## Main course
1. A member gives the book's title, its author and who suggested it. [t:02-8]
2. The member sees the book on the list straight away, at the top of the books not yet read. [t:02-8]

## Rules
- Title: required, up to 200 characters. [t:02-9]
- Author: optional, since some books are anthologies; up to 100 characters. [t:02-9]
- Who suggested it: required, a name typed in, up to 60 characters; it may be someone outside the group, so it is not chosen from the members. [t:02-9]
- The same title and author cannot be on the list twice; capital letters do not make a book different. [t:02-12]
- See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-4]

## When something goes wrong
- The book is already on the list: the member is told so and shown where it is. [t:02-10]
- See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list). [t:03-4]
- See [A change that is not saved](../rules.md#a-change-that-is-not-saved). [t:03-4]

## Empty, none and waiting
While saving, the member is shown that the book is being saved. [t:02-11]

## Example
Input: Ana adds "Piranesi" by Susanna Clarke, suggested by Tom; then "piranesi" by "susanna clarke" is added again. Expected: Piranesi appears at the top of the books not yet read with "suggested by Tom", and the second entry is refused as already on the list. [t:02-12]

## Done when
- A member who gives a title, an author and who suggested it sees the book at the top of the books not yet read. [t:02-8]
- See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-7]
- A book whose title and author are already on the list, ignoring capital letters, is refused, and the member is shown where it is. [t:02-12]
- See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list). [t:03-7]
- See [A change that is not saved](../rules.md#a-change-that-is-not-saved). [t:03-7]

## See also
- [Book](../data.md#book); [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long); [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list); [A change that is not saved](../rules.md#a-change-that-is-not-saved); [Who may do what](../access.md#who-may-do-what)
