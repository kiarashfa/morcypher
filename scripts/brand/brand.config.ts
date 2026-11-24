import type { BrandConfig } from './brand.ts';

/**
 * Social card of morcypher: the one image used for link previews and for the GitHub social preview.
 * Edit the values below and run `npm run brand`; the layout itself is in brand.ts.
 * Paths are relative to the folder that holds `public/`.
 */
export default {
  name: 'morcypher',
  // The wordmark as HTML. The families are the ones listed in `fonts`; an accent letter is a coloured span.
  wordmark: `<span style="font-family:JBMono;font-weight:700;letter-spacing:-.04em">MorCypher</span>`,
  wordmarkSize: 140,
  // One short creative line, specific to this project.
  line: 'Tap it. Hear it. Decode it.',
  background: '#0a0c10',
  // Accent: rules, diamonds, first glow and most lights. Secondary: second glow and some lights.
  primary: '#f8a838',
  secondary: '#e0702a',
  // The icon tile shown on the card.
  icon: 'public/favicon/android-chrome-512x512.png',
  bodyFont: 'Grotesk',
  fonts: [
    { family: 'JBMono', file: 'scripts/brand/fonts/jetbrains-mono-700.woff2', weight: 700 },
    { family: 'Grotesk', file: 'scripts/brand/fonts/space-grotesk-500.woff2', weight: 500 },
  ],
  output: 'public/og-image.jpg',
} satisfies BrandConfig;
