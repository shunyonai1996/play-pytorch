import React, { useState } from 'react';
import { ImageUpload } from './components/ImageUpload';
import { PredictionResult } from './components/PredictionResult';
import { predictImage, PredictionResult as PredictionResultType, ApiError } from './utils/api';
import './App.css';

function App() {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [result, setResult] = useState<PredictionResultType | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleImageSelect = (file: File) => {
    setSelectedFile(file);
    setResult(null);
    setError(null);
  };

  const handlePredict = async () => {
    if (!selectedFile) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const predictionResult = await predictImage(selectedFile);
      setResult(predictionResult);
    } catch (err) {
      if (err instanceof ApiError) {
        setError(`API Error (${err.status}): ${err.message}`);
      } else if (err instanceof Error) {
        setError(err.message);
      } else {
        setError('An unknown error occurred');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>CIFAR-10 Image Classifier</h1>
        <p>Upload an image to classify it into one of 10 categories</p>
      </header>

      <main className="App-main">
        <div className="upload-section">
          <ImageUpload onImageSelect={handleImageSelect} disabled={loading} />

          {selectedFile && (
            <button
              className="predict-button"
              onClick={handlePredict}
              disabled={loading}
            >
              {loading ? 'Analyzing...' : 'Classify Image'}
            </button>
          )}
        </div>

        <PredictionResult result={result} loading={loading} error={error} />
      </main>

      <footer className="App-footer">
        <p>Categories: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck</p>
      </footer>
    </div>
  );
}

export default App;