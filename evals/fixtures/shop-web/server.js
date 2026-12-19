// Exits on the first missing variable, so a run shows which names are unset.
const need = ["DATABASE_URL", "PORT", "STRIPE_SECRET_KEY", "SENTRY_DSN"];
const missing = need.filter((name) => !process.env[name]);
if (missing.length) {
  console.error("missing: " + missing.join(","));
  process.exit(1);
}
console.log("shop-web ready on " + process.env.PORT);
