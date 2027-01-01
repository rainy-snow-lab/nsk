# Novosibirsk

A 3D walking game set in Novosibirsk in winter. It covers the centre and north of the right bank, and the left bank with Karl Marx Square. You start on Lenin Square or at another place of your choice.

Houses, roads and stops are built from map data, and the relief comes from a satellite elevation model. You can walk, ski, drive a car, and ride buses, trolleybuses, trams and the metro. The game speaks Russian and English; the switch is on the start screen.

The hour follows the clock of the real Novosibirsk, stays where you set it, or runs by itself, a day in a quarter of an hour. After dark every street lamp, shop window, headlight and garland lights the snow and the walls around it, and in hard frost pillars of light stand over the lamps.

Cars have weight: a blow pushes, turns and dents them, lamps and windows break, signs, litter bins and light fences fall, and the other driver gets out to talk. There are 47 petrol stations where you fill the tank yourself or let the attendant do it, and car services that repair the damage.

You can work as a taxi driver, a courier or the driver of a bus, trolleybus or tram, and spend the money on petrol, repairs, clothes, cars and a flat. What everything pays and costs is kept in `econ.js`.

The car radio has eight stations with 46 pieces recorded for the game: electronic music, rock, lo-fi, waltzes with a bayan, jazz, classical music, holiday songs and talk shows. How they were made is described in `tools/music`.

There are two stories to play: "New Year's Eve" (a postcard of 1961 and a walk before midnight, about 40 minutes) and "A Two-Day Stop" (two identical backpacks are swapped on a train, and a Swedish traveller has two days to find the one with his passport, about 40 minutes). Each story has its own music, written for the game. Between them the city has small incidents of its own: a car stuck in the snow, a lost dog, a game of chess on a bench.

**Play:** https://rainy-snow-lab.github.io/nsk/

## Running it locally

There is no build step. Any static web server will do:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` directly as a file does not work, because the browser will not load the game data that way.

## Testing and releasing

You need [Playwright](https://playwright.dev/) and a web server running in the project root:

```bash
node tests/tour.js http://localhost:8000/ places
node tests/monkey.js http://localhost:8000/ 1 40
node tests/impact.mjs
node tests/economy.mjs
```

The first command tours the city; instead of `places` it also accepts `weather`, `modes`, `photo` and `memory`. The second plays at random: the first number sets the sequence of actions, the second is the duration in seconds. The third checks the physics of car collisions, the fourth the balance of earnings and prices; they need neither a browser nor a server.

After changing any file, rebuild the list used for offline play:

```bash
python3 tools/build_sw.py
```

## Reporting a bug

Please open an [issue](https://github.com/rainy-snow-lab/nsk/issues) and say where in the city it happened, on which device and in which browser. A screenshot helps.

## Sources and licences

The game code is released under the [MIT licence](LICENSE). That licence does not cover the map, the relief, or third-party models, textures and sounds. They have their own licences, listed below and in [`licenses.txt`](licenses.txt).

- **Map:** © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors (ODbL) and [Overture Maps](https://docs.overturemaps.org/attribution/).
- **Road signs:** several hundred real signs come from [Mapillary](https://www.mapillary.com) map features, © Mapillary contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The pictures of the signs are drawn by the game after GOST R 52290.
- **Relief:** [Copernicus DEM GLO-30](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM), © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA.
- **Dogs and the fox:** from the game [0 A.D.](https://github.com/0ad/0ad), © [Wildfire Games](http://www.wildfiregames.com/), [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/), modified and distributed under the same terms.
