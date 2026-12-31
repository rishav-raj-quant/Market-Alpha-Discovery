"""03_Alpha_Signal_Discovery.py - Alpha Signal Discovery Engine"""
import pandas as pd
import numpy as np
from typing import Dict
from sklearn.preprocessing import StandardScaler

class AlphaSignalDiscoveryNotebook:
    def __init__(self, features_df: pd.DataFrame, returns: pd.Series):
        self.features = features_df
        self.returns = returns
        self.signals = {}
        self.alpha_scores = {}
    
    def calculate_feature_returns_correlation(self) -> Dict:
        """Calculate same-index feature/return correlations for exploratory analysis.\n\n        This is not a future-return prediction test; align or shift the data\n        and use chronological validation before interpreting the correlations.\n        """
        correlations = {}
        for col in self.features.columns:
            if self.features[col].notna().sum() > 0:
                correlations[col] = self.features[col].corr(self.returns)
        return correlations
    
    def generate_alpha_scores(self) -> pd.DataFrame:
        """Generate an in-sample composite score from the supplied full dataset.\n\n        The scaler and correlation weights are fitted on all supplied rows, so\n        this method is not an out-of-sample evaluation.\n        """
        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(self.features.fillna(0))
        correlations = self.calculate_feature_returns_correlation()
        weights = np.array([\n            abs(correlations[col]) if col in correlations and np.isfinite(correlations[col]) else 0.0\n            for col in self.features.columns\n        ])
        weights = weights / weights.sum() if weights.sum() > 0 else weights
        self.alpha_scores['composite_alpha'] = pd.Series(scaled_features @ weights, index=self.features.index)
        return pd.DataFrame(self.alpha_scores)
    
    def identify_trading_signals(self, threshold: float = 0.5) -> pd.DataFrame:
        """Identify buy/sell signals based on alpha."""
        alpha = self.alpha_scores.get('composite_alpha', pd.Series(0))
        self.signals['buy_signal'] = alpha > threshold
        self.signals['sell_signal'] = alpha < -threshold
        return pd.DataFrame(self.signals)
    
    def backtest_signals(self) -> Dict:
        """In-sample signal summary only; no shifting, fees, slippage or execution model."""
        signals_df = self.identify_trading_signals()
        returns_when_long = self.returns[signals_df['buy_signal']]
        returns_when_short = -self.returns[signals_df['sell_signal']]
        return {'long_return': returns_when_long.mean(), 'short_return': returns_when_short.mean()}

def main():
    print("Alpha Signal Discovery")

if __name__ == "__main__":
    main()
