<script lang="ts">
  // Bandera dibujada en SVG (no emoji): se ve igual en todos los sistemas,
  // incluido Windows, que NO renderiza los emojis de bandera.
  import { DEFAULT_LOCALE, type Locale } from '$lib/i18n/locale';
  let { locale = DEFAULT_LOCALE }: { locale?: Locale } = $props();
</script>

<svg viewBox="0 0 60 42" width="26" height="18" role="img" aria-label={locale}
  class="shadow-sm" style="border-radius: 4px; display: block;">
  <defs><clipPath id="flag-clip"><rect width="60" height="42" rx="5" /></clipPath></defs>
  <g clip-path="url(#flag-clip)">
    {#if locale === 'es'}
      <rect width="60" height="42" fill="#AA151B" />
      <rect y="10.5" width="60" height="21" fill="#F1BF00" />
    {:else if locale === 'fr'}
      <rect width="60" height="42" fill="#FFFFFF" />
      <rect width="20" height="42" fill="#0055A4" />
      <rect x="40" width="20" height="42" fill="#EF4135" />
    {:else if locale === 'de'}
      <rect width="60" height="14" fill="#000000" />
      <rect y="14" width="60" height="14" fill="#DD0000" />
      <rect y="28" width="60" height="14" fill="#FFCE00" />
    {:else if locale === 'en'}
      <rect width="60" height="42" fill="#012169" />
      <path d="M0,0 L60,42 M60,0 L0,42" stroke="#FFFFFF" stroke-width="8" />
      <path d="M0,0 L60,42 M60,0 L0,42" stroke="#C8102E" stroke-width="4" />
      <rect x="25" width="10" height="42" fill="#FFFFFF" />
      <rect y="16" width="60" height="10" fill="#FFFFFF" />
      <rect x="27" width="6" height="42" fill="#C8102E" />
      <rect y="18" width="60" height="6" fill="#C8102E" />
    {:else if locale === 'au'}
      <rect width="60" height="42" fill="#012169" />
      <g transform="scale(0.5)">
        <path d="M0,0 L60,42 M60,0 L0,42" stroke="#FFFFFF" stroke-width="8" />
        <path d="M0,0 L60,42 M60,0 L0,42" stroke="#C8102E" stroke-width="4" />
        <rect x="25" width="10" height="42" fill="#FFFFFF" />
        <rect y="16" width="60" height="10" fill="#FFFFFF" />
        <rect x="27" width="6" height="42" fill="#C8102E" />
        <rect y="18" width="60" height="6" fill="#C8102E" />
      </g>
      <polygon points="15.00,26.80 15.86,30.22 19.07,28.76 16.93,31.56 20.07,33.16 16.54,33.23 17.26,36.69 15.00,33.98 12.74,36.69 13.46,33.23 9.93,33.16 13.07,31.56 10.93,28.76 14.14,30.22" fill="#FFFFFF" />
      <polygon points="49.00,31.20 49.38,32.71 50.80,32.07 49.85,33.31 51.24,34.01 49.68,34.04 50.00,35.57 49.00,34.37 48.00,35.57 48.32,34.04 46.76,34.01 48.15,33.31 47.20,32.07 48.62,32.71" fill="#FFFFFF" />
      <polygon points="40.50,24.95 40.84,26.30 42.10,25.72 41.26,26.83 42.50,27.46 41.11,27.49 41.39,28.85 40.50,27.78 39.61,28.85 39.89,27.49 38.50,27.46 39.74,26.83 38.90,25.72 40.16,26.30" fill="#FFFFFF" />
      <polygon points="45.50,13.60 45.81,14.85 46.99,14.32 46.20,15.34 47.35,15.92 46.06,15.95 46.32,17.21 45.50,16.22 44.68,17.21 44.94,15.95 43.65,15.92 44.80,15.34 44.01,14.32 45.19,14.85" fill="#FFFFFF" />
      <polygon points="53.00,22.80 53.28,23.92 54.33,23.44 53.63,24.36 54.66,24.88 53.51,24.90 53.74,26.03 53.00,25.15 52.26,26.03 52.49,24.90 51.34,24.88 52.37,24.36 51.67,23.44 52.72,23.92" fill="#FFFFFF" />
      <polygon points="44.20,21.15 44.45,21.86 45.20,21.88 44.60,22.33 44.82,23.05 44.20,22.62 43.58,23.05 43.80,22.33 43.20,21.88 43.95,21.86" fill="#FFFFFF" />
    {:else if locale === 'us'}
      {#each Array.from({ length: 13 }) as _, i}
        <rect y={(i * 42) / 13} width="60" height={42 / 13} fill={i % 2 === 0 ? '#B22234' : '#FFFFFF'} />
      {/each}
      <rect width="27" height="22.6" fill="#3C3B6E" />
      {#each [4, 10, 16, 22] as cx}
        {#each [4, 10, 16] as cy}
          <circle {cx} {cy} r="1.1" fill="#FFFFFF" />
        {/each}
      {/each}
    {:else if locale === 'br'}
      <rect width="60" height="42" fill="#009C3B" />
      <polygon points="30,4 55,21 30,38 5,21" fill="#FFDF00" />
      <circle cx="30" cy="21" r="8.5" fill="#002776" />
    {:else if locale === 'tr'}
      <rect width="60" height="42" fill="#E30A17" />
      <circle cx="22" cy="21" r="9" fill="#FFFFFF" />
      <circle cx="25" cy="21" r="7.2" fill="#E30A17" />
      <polygon points="36,21 37.6,16.2 39.2,21 44,21 40.1,23.8 41.7,28.6 36,25.6 30.3,28.6 31.9,23.8 28,21" fill="#FFFFFF" />
    {/if}
  </g>
</svg>
