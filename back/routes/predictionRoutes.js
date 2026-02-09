const express = require('express');
const router = express.Router();
const auth = require('../middlewares/authMiddleware');
const predictionController = require('../controllers/predictionController');

router.post('/predict', auth, predictionController.predict);

module.exports = router;
