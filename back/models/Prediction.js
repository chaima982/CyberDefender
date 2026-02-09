const mongoose = require('mongoose');

const predictionSchema = new mongoose.Schema({
  userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
  input: Object,
  result: String
}, { timestamps: true });

module.exports = mongoose.model('Prediction', predictionSchema);
