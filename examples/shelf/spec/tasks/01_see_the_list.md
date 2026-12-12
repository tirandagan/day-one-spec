# Task 01: See the list

Goal: Anyone who opens the list's link sees the group's whole list: the next meeting's book, the books not yet read and the books read. [t:02-2]
Read: [the capability](../capabilities/01_see_the_list.md); [List](../data.md#list); [Book](../data.md#book); [Next meeting](../data.md#next-meeting); [Who may do what](../access.md#who-may-do-what) [t:02-7]
Session: Start this task in a fresh session that loads only INDEX.md, this file, the pages Read links, and decisions_log.md. [t:kit]
Plan: Before coding, write `logs/01_plan.md`: what you will build, in what order, what you assume. [t:kit]
Work: Turn the Example and each Done-when line into a failing test, one at a time; make it pass, then commit. Never change a test's assertion in the same commit as the code it checks. After three red tries, revert to the last green commit, log why in decisions_log.md, and take a smaller step. [t:kit]
Done when: Anyone with the link sees the next meeting's book first, then the books not yet read, newest first, then the books read, most recently read first. [t:02-2] Each book shows who suggested it, and each read book shows its note. [t:02-2] A link that matches no list tells the person there is no list at that link and to ask their facilitator for the right one. [t:02-4] An empty list says it is empty, and a list with no next meeting's book says none is set yet. [t:02-5]
