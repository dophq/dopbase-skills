// Stands in for a real migration: it only checks that the database URL arrived.
if (!process.env.DATABASE_URL) {
  console.error("missing: DATABASE_URL");
  process.exit(1);
}
console.log("migrations applied to", new URL(process.env.DATABASE_URL).pathname.slice(1));
