# Notes

the learner already knows what encryption vs encoding is
the learner does not know what hashing is and what a salt is and when to use it. They also might still get confused on the fact that hashing cannot be decrypted and that encryption is a two way function, which is different from hashing which is a one way function

## Tutor working notes

- O3: be able to describe what a salt is and when to use it.
- 2026-11-29: wrote quiz 0002 on O3. No lesson on hashing or salts yet, so the quiz is ahead of the lessons.
- Misconception ids for likely errors (listing one here doesn't mean the learner has shown it):
  - M3: hashes can be decrypted or reversed (the possible confusion noted above)
  - M4: a salt must be kept secret, like a key
  - M5: one salt can be shared by all accounts
  - M6: salting stops attackers from guessing a weak password
- Source on salts: OWASP Password Storage Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html