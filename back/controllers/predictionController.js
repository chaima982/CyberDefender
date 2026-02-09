const axios = require('axios');
const Prediction = require('../models/Prediction');

exports.predict = async (req, res) => {
  try {
    const flaskRes = await axios.post(
      `${process.env.FLASK_URL}/predict`,
      req.body
    );

    await Prediction.create({
      userId: req.user.id,
      input: req.body,
      result: flaskRes.data.attack_type
    });

    res.json(flaskRes.data);
  } catch (err) {
    res.status(500).json({ error: "Erreur de prédiction" });
  }
};
