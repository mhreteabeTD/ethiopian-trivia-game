/**
 * Single registry for all games. Add new games here only.
 */
export const games = [
  {
    id: 'whoami',
    engine: 'whoami',
    icon: '🎭',
    loadComponent: () => import('./whoami/index.jsx'),
  },
  {
    id: 'feud',
    engine: 'feud',
    icon: '👨‍👩‍👧‍👦',
    loadComponent: () => import('./feud/index.jsx'),
  },
  {
    id: 'jeopardy',
    engine: 'jeopardy',
    icon: '📋',
    loadComponent: () => import('./jeopardy/index.jsx'),
  },
  {
    id: 'mashup',
    engine: 'mashup',
    icon: '🎨',
    loadComponent: () => import('./mashup/index.jsx'),
  },
  {
    id: 'songguess',
    engine: 'songguess',
    icon: '🎵',
    loadComponent: () => import('./songguess/index.jsx'),
  },
];
