/**
 * Task Tracker API - server entry point.
 *
 * Run with: npm run dev  (or, after building: npm start)
 */

import { createApp } from "./app";

const app = createApp();
const PORT = Number(process.env.PORT) || 8000;

app.listen(PORT, () => {
  // eslint-disable-next-line no-console
  console.log(`Task Tracker API listening on http://localhost:${PORT}`);
});
