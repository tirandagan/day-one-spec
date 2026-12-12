# Task 02: Add a book

Goal: A member adds a book to the list and says who suggested it. [t:01-1]
Read: [the capability](../capabilities/02_add_a_book.md); [Book](../data.md#book); [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long); [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list); [A change that is not saved](../rules.md#a-change-that-is-not-saved); [Who may do what](../access.md#who-may-do-what) [t:03-5]
Session: Start this task in a fresh session that loads only INDEX.md, this file, the pages Read links, and decisions_log.md. [t:kit]
Plan: Before coding, write `logs/02_plan.md`: what you will build, in what order, what you assume. [t:kit]
Work: Turn the Example and each Done-when line into a failing test, one at a time; make it pass, then commit. Never change a test's assertion in the same commit as the code it checks. After three red tries, revert to the last green commit, log why in decisions_log.md, and take a smaller step. [t:kit]
Done when: A member who gives a title, an author and who suggested it sees the book at the top of the books not yet read. [t:02-8] See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-7] A book whose title and author are already on the list, ignoring capital letters, is refused, and the member is shown where it is. [t:02-12] See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list). [t:03-7] See [A change that is not saved](../rules.md#a-change-that-is-not-saved). [t:03-7]
