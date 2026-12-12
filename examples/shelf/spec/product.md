# Product

## Purpose
Helps a small reading group keep one shared list of the books it has suggested and read, and know the next meeting's book, by letting members add books and mark them read and letting the facilitator set the next meeting's book. [t:01-1]
Today the list lives in a chat thread and in one person's notebook, so suggestions get lost and someone has to ask before every meeting what the group is reading next. [t:01-2]
It works when anyone who opens the link sees every suggested book with who suggested it, which books the group has read with their notes, and the next meeting's book, without asking anyone. [t:01-2]

## Users
- Member: adds books and marks them read. [t:01-1]
- Facilitator: sets the next meeting's book and removes books, and can also do anything a member can. [t:01-3]
- Visitor: anyone with the link, who sees the list and changes nothing. [t:01-1]
- Operator: hosts and looks after the application for every group that uses it, and takes no part in any group's list. [t:01-3]

## Assumptions and constraints
- A group is small, from a handful of people up to about twenty, who know and trust each other; if a group is larger, the list is longer and nothing else changes. [t:01-5]
- Members do not pretend to be one another; if one does, they can change the list under another member's name, and the facilitator removes the wrong entries. [t:01-5]
- The application needs no outside service, not even email; a group that wants reminders waits for the Later item. [t:01-5]

## Scope

### In
1. [See the list](capabilities/01_see_the_list.md) [t:01-4]
2. [Add a book](capabilities/02_add_a_book.md) [t:01-4]
3. [Mark a book read](capabilities/03_mark_a_book_read.md) [t:01-4]
4. [Set the next meeting's book](capabilities/04_set_the_next_meetings_book.md) [t:01-4]
5. [Remove a book](capabilities/05_remove_a_book.md) [t:01-4]

### Out
- Buying books. [t:01-4]
- Ratings. [t:01-4]
- More than one group per list. [t:01-4]

### Later
- A reminder before each meeting. [t:01-4]
