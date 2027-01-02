const db = require('./db');

async function findUser(req, res) {
  const user = await db.query("SELECT * FROM users WHERE id = '" + req.params.id + "'");
  res.json(user);
}

module.exports = { findUser };
