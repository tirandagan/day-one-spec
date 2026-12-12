# Task 04: Set the next meeting's book

Goal: The facilitator sets which book the next meeting is about, and the meeting's date. [t:02-20]
Read: [the capability](../capabilities/04_set_the_next_meetings_book.md); [Next meeting](../data.md#next-meeting); [Book](../data.md#book); [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list); [A change that is not saved](../rules.md#a-change-that-is-not-saved); [Who may do what](../access.md#who-may-do-what) [t:03-5]
Session: Start this task in a fresh session that loads only INDEX.md, this file, the pages Read links, and decisions_log.md. [t:kit]
Plan: Before coding, write `logs/04_plan.md`: what you will build, in what order, what you assume. [t:kit]
Work: Turn the Example and each Done-when line into a failing test, one at a time; make it pass, then commit. Never change a test's assertion in the same commit as the code it checks. After three red tries, revert to the last green commit, log why in decisions_log.md, and take a smaller step. [t:kit]
Done when: A set book and its date appear at the top of the list for everyone. [t:02-20] Setting another book replaces the previous one. [t:02-20] A missing date, or a date in the past, is refused. [t:02-22] A book already read cannot be set, and the facilitator can choose another. [t:02-22] See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list). [t:03-7] With no book left that is not yet read, the facilitator is told to add a book first. [t:02-23]
