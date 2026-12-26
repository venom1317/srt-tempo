# srt-tempo

Retime numbered SRT subtitles for a speed change. Put the playback multiplier on line one above the SRT. Copy the decoded srt field into your editor. Times round to milliseconds. Styling in dialogue is retained. Timing line extensions are unsupported.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
1.25
1
00:00:01,000 --> 00:00:03,000
Ready?
~~~

### Expected JSON

~~~json
{
  "count": 1,
  "srt": "1\n00:00:00,800 --> 00:00:02,400\nReady?\n"
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
