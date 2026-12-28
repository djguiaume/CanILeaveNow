# Can I leave now

A simple page that says if you can get off work yet. In French.

Open it: https://djguiaume.github.io/CanILeaveNow/

- Tap the door when you arrive. You can also type the time.
- The page follows the clock and answers: not yet, almost, or yes. The line shows your arrival, your break, now and the time you can leave.
- The door opens a little in the last hour, and wide when your day is complete.
- Work time and break are in the settings. A break counts for 30 minutes at least, and is always added to the day.
- The sun follows its arc over the line, from sunrise to sunset, and the window shows what it looks like outside. Choose a city in the settings, or use your position.
- It works offline after the first visit. Nothing is loaded from another site, and sunrise and sunset are worked out in the page.
- Your times and your place stay in your browser. There is no account and no server.

"Use my position" asks the browser, and nothing is sent by the page. Without a connection some computers cannot find their position, so pick a city there.

## Change it

Edit `src/index.html`, then run `python3 build.py`. It puts the font inside the page and writes `index.html`. `sw.js` keeps the copy used offline.

The drawing style comes from [coffeeTime](https://github.com/djguiaume/coffeeTime). The font is Shantell Sans, under the SIL Open Font License (`src/ShantellSans-OFL.txt`).
