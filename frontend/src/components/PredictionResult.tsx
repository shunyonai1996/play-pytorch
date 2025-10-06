import React from 'react';
import { PredictionResult as PredictionResultType } from '../utils/api';

interface PredictionResultProps {
  result: PredictionResultType | null;
  loading: boolean;
  error: string | null;
}

export const PredictionResult: React.FC<PredictionResultProps> = ({ result, loading, error }) => {
  if (loading) {
    return (
      <div className="result-container">
        <div className="loading">
          <div className="spinner"></div>
          <p>Analyzing image...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="result-container">
        <div className="error">
          <p>❌ Error: {error}</p>
        </div>
      </div>
    );
  }

  if (!result) {
    return null;
  }

  return (
    <div className="result-container">
      <div className="main-result">
        <h3>Prediction Result</h3>
        <div className="primary-prediction">
          <span className="label">{result.label}</span>
          <span className="score">{(result.score * 100).toFixed(1)}%</span>
        </div>
      </div>

      <div className="all-predictions">
        <h4>All Predictions:</h4>
        <div className="predictions-list">
          {result.all_predictions.map((pred, index) => (
            <div key={index} className="prediction-item">
              <span className="prediction-label">{pred.label}</span>
              <div className="prediction-bar">
                <div
                  className="prediction-fill"
                  style={{ width: `${pred.score * 100}%` }}
                ></div>
              </div>
              <span className="prediction-score">{(pred.score * 100).toFixed(1)}%</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};