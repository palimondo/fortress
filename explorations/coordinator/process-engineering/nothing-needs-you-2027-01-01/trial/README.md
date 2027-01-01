<!-- The scripts of the trial of 1 January 2027: a message held back and written again before it is shown, and how well words and small models find the sentences among the coordinator's 12,820 messages. What came of it: ../BEFORE-HE-READS.md. -->

# The trial

- `hold.py 'TEXT'`: one script for two hooks. At `MessageDisplay` it shows TEXT in place of a message that holds "Nothing waits for you", and at `Stop` it sends the session back to write the message again. It was tried in a throwaway session, started with `--setting-sources '' --settings FILE --input-format stream-json --output-format stream-json`, the form in which the cloud runs the coordinator's session. It is a trial and no hook for use.
- `words.py`: the filter by words, and what it finds in all messages.
- `wide.py`: the same with the wordings of `../sweep.py`.
- `judge.py MODEL N`: N clear cases, N other messages that the wide wordings find, and N others at random, each put to the model with `judge.txt`.
