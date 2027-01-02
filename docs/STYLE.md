# Site Style

How mrmaling.com should look. Fonts and colors come from
[`public/brand.json`](../public/brand.json); everything else is in
[`tokens.css`](../public/assets/css/tokens.css). This page says how to use them.

The hand-drawn outlines, lines, books, map and globe are drawn by
`node tools/hand/build.js` into `public/assets/hand/`. `site.css` holds the
header, `hand.css` the site pages, and `games.css` both map games.

## Boxes

- A box is a button, a field, a list, a fact, a source card, a pop-up, or the
  one white sheet on an inner page. Nothing else gets a box.
- Every box has an uneven, hand-drawn ink outline with rounded corners.
- A page title sits above the white sheet, never inside it.
- The space inside a fact box is even on all four sides.
- The debate page keeps a separate box for each link and each fact.

## Lines and highlights

- Shelf lines are thin and flat, the same as the line under the header colors.
- The five header colors have straight edges, and each is slightly askew.
- A highlight's left edge lines up with the text below it, not its first letter.

## Home

- The highlighter line from the header (five colors over an ink line) divides
  the main sections. Each one puts the five colors in a different order.
- References sits on a flat, strong color, `--band-references`, edge to edge.
- Games and Class Assignments show the page's colored circles. The pattern runs
  on behind References, so it picks up again below as if it never stopped.
- The section title is the largest text in its section.
- A topic list is one column on white, under its shelf of books.
- Shelf headers side by side sit on the same level, even when one shelf has two
  rows of books.

## Hover

- Only the thing being pointed at moves: one book, or one game's picture.
  Pointing at a shelf's header does not lift its books.
- A tab turns bold. It is never underlined.

## Games

- The site header stays at the top of the screen while a game is played, except on
  screens under 500px tall. Scrolling zooms the globe only when the mouse is on it.
- The map and the card together fill the screen's width. The card keeps the same width
  and text size on every large screen, and the map takes the rest, as tall as it can be
  without running off the bottom. `public/assets/js/game-fit.js` does this for both games.
- Choose + Spell starts with a white map. A state or country gets a color only once it
  is answered. It always covers every state or country, with no region or round size.
- The side panel (question, progress bar, and state or country outline) keeps an
  outline and a white background.
- Each fact has its own color and outline. Boxes that touch never share a color.
- Fifty States pairs Population with Area, and GDP with GDP / Capita.
- No extra space under the state or country name.
- The two games' cards, pop-ups, and Spell It help are identical except for content.
  World Countries is the reference: change it first, then match Fifty States.
- Spell It shows one empty box per letter and fills in only the letters guessed in
  the right spot.
- Fifty States facts show their source numbers. World Countries facts have none
  recorded.
- An odd box at the end of a card fills its row.
- Return presses a card's or pop-up's main button. That button has no outline around
  it unless the student is moving around with Tab, who needs to see where they are.

## Fact library

- One fact is one card. It shows the state or country, the fact, and the
  category, and nothing else.
- Each state or country has a pile. Newest facts come first, and the last card
  says how many facts are still locked.
- One button stacks every open fact together, and the same button splits them.
- Search is one small field on the button's row.
- No paragraph under the "X of X Facts Unlocked" line.
- The category sets the card's color, and is always named on the card:

| Color | Categories |
| --- | --- |
| `--t-blue` | Geography |
| `--t-green` | Nature, plants, and animals |
| `--t-orange` | History, government |
| `--t-purple` | Culture, religions, and holidays |
| `--t-yellow` | Economy, top exports |
| `--t-red` | People, science, inventions |
| `--sheet` | Facts still locked |

## Small screens

- Up to 860px wide, search is a magnifying glass at the end of the tabs. A tap
  opens the field over the tabs. Escape or a tap elsewhere closes it.
- Up to 700px wide, a game shows New Round, Options, and Library in one row.
  Options opens the region or continent, the round size, and the toggles.
- Buttons and links are at least 44px high.

## Teacher site

- Pages use the full width of the screen. Only long paragraphs stop at 75
  characters a line.
- The tabs sit in the middle of the header, between the site title and the
  Viewing menu. They drop below the title only when the screen is too narrow.
- Every gap, margin, and padding is one of five steps: 4, 8, 16, 24, or 40px
  (`--s1` to `--s5` in `teachers.css`).
- Words, questions, classes, and teachers are cards with the same hand-drawn
  outline and fill as the fact library's cards. Buttons and fields have one clean
  2px line with uneven corners.
- Teachers are a one-column list, with anyone waiting for approval at the top.
- Section titles, field titles, and the word on a card sit on the site's rounded
  highlight, the same shape as the one behind the site title. Each class title
  keeps one color everywhere in the Word Bank.
- Words are grouped by class. A class title opens and closes its words.
- A word card is as big as its definition. Cards side by side differ in color
  and tilt about 1 degree at most. Pointing at one straightens and lifts it.
- A click turns a word card over to the class, unit, week, and its buttons.
- Help for a field goes inside the field, not under its title.

## Words

- Title Case for titles, buttons, tabs, and labels. Button text is centered.
- The section is "References," never "Reference" or "Reference Resources."
- "GDP / Capita," with "(PPP)" only where the figures are PPP.
