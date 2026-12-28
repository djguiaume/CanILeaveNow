# Can I leave now

A simple page that says if you can get off work yet. In French and English.

Open it: https://djguiaume.github.io/CanILeaveNow/

- One button follows your day: "I'm here", "I'm off to lunch", "I'm back". Each tap notes the time, and can be undone for 15 seconds. Tapping the door also works when you arrive.
- Forgot to tap? Type or correct the three times under the button. Emptying one removes it.
- The page follows the clock and answers: not yet, almost, or yes. The line shows your arrival, your break, now and the time you can leave.
- The door opens a little in the last hour, and wide when your day is complete.
- The departure time uses your real break, which counts for the minimum in the settings at least (30 minutes at first). A break that runs long pushes the departure back.
- Work time, your usual break, the minimum break and the language are in the settings. The usual break is used until you enter the real one. Times there can be typed as 8.4 or 8:24.
- The sun follows its arc over the line, from sunrise to sunset, and the window shows what it looks like outside. Type a city in the settings (about 1,500: every capital, the cities of about 500,000 people or more, and smaller ones in Switzerland and France), or use your position. Times stay on your device's clock.
- It works offline after the first visit. Nothing is loaded from another site, and sunrise and sunset are worked out in the page.
- Your times and your place stay in your browser. There is no account and no server.

"Use my location" asks the browser, and nothing is sent by the page. Without a connection some computers cannot find their position, so pick a city there.

## Change it

Edit `src/index.html`, then run `python3 build.py`. It puts the font and the cities inside the page and writes `index.html`. `src/cities.py` says how the city list was made. `sw.js` keeps the copy used offline.

The drawing style comes from [coffeeTime](https://github.com/djguiaume/coffeeTime). The font is Shantell Sans, under the SIL Open Font License (`src/ShantellSans-OFL.txt`). The cities come from [GeoNames](https://www.geonames.org/), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with names and suburbs' populations from [Natural Earth](https://www.naturalearthdata.com/).
