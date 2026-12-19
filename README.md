# Aryan Tawde | Developer Profile Card

A responsive profile card for a final-year IT engineering student in Mumbai focused on Java backend development. Visitors can explore Aryan’s technical skills, open his professional profiles and download his contact details.

## Features

- Java, Spring Boot and SQL badges with text labels and inline icons
- Links to [GitHub](https://github.com/aryantawade123-sys) and [LinkedIn](https://www.linkedin.com/in/aryan-tawde-865793357)
- Light and dark themes with a keyboard-accessible toggle
- A locally generated vCard and a status message when the download starts
- Visible keyboard focus and support for reduced motion

## Technologies

The entire page lives in `index.html`. HTML provides the structure and inline SVG artwork. CSS uses Grid, Flexbox, media queries and custom properties for layout and colours. Vanilla JavaScript handles theme selection and file downloads. No dependencies or build tools are required.

On page load, a saved choice in `localStorage` takes priority. Without one, `matchMedia` checks the system colour scheme. Choosing a theme saves it for future visits when browser storage is available.

## Run locally

1. Download or clone this repository.
2. Open `index.html` in a modern browser.
3. Try the theme button and refresh the page. Select **Save Contact** to download `Aryan-Tawde.vcf`.

The card works offline. Opening external profiles requires an internet connection. Browser settings can affect storage for local files.

Before publishing, replace the placeholder email `aryan.tawde@example.com` in the vCard with an address you are comfortable sharing publicly.

## Testing results

The following checks used headless Google Chrome on the local HTML file. External URLs were checked separately.

| Check | Observed result |
| --- | --- |
| First visit | With no saved preference, the page matched both emulated light and dark system settings. |
| Saved preference | Both manual selections persisted after refresh and overrode the opposite system setting. |
| Responsive layout | No horizontal overflow at 320 × 568, 390 × 844, 441 × 800, 768 × 1024 or 1440 × 900 in either theme. |
| Keyboard | Tab reached the toggle, GitHub, LinkedIn and Save Contact in order. Both links had focus outlines. Enter and Space operated the toggle. Enter started the download. |
| Accessibility | Chrome exposed named links and buttons and a status region. Minimum measured contrast for sampled text and controls was 5.48 to 1 in light mode and 6.82 to 1 in dark mode. |
| Contact | Chrome downloaded the vCard. The file contained the expected name, title, placeholder email and location. The download message appeared. |
| JavaScript | No console errors or uncaught exceptions were observed during the tests. |
| Profile links | Both destinations matched the supplied URLs. GitHub returned HTTP 200. LinkedIn returned HTTP 999 to the automated request, so the destination remains unverified. |

These checks used emulated viewport sizes. Physical devices, other browsers, screen readers and contact import into a phone were not tested.

## Deploy with GitHub Pages

1. Create a public GitHub repository and commit `index.html` and `README.md` to the root of the `main` branch.
2. Open **Settings → Pages** in the repository.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select **main** and **/(root)**, then click **Save**.
5. Once deployment finishes, open **Visit site** in Pages settings. Check both profile links and the contact download on the published page.

For details, see [GitHub’s publishing source guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
