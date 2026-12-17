import matplotlib.pyplot as plt
import numpy as np
import scipy.signal as signal

print("Para processar computacionalmente os sinais de EEG das páginas do documento, utiliza-se o pacote scipy.signal e numpy. O fluxo inclui filtragem, processamento de épocas e cálculo da Densidade Espectral de Potência (PSD) via FFT / Método de Welch.\n\n")

# 1. Parâmetros de Aquisição
fs = 256.0  # Frequência de amostragem em Hz
t = np.linspace(0, 10, int(fs * 10), endpoint=False)  # Segmento de 10 segundos

# Sinal simulado (Alfa a 10Hz, Delta a 2Hz e ruído gaussiano)
eeg_signal = (
    15 * np.sin(2 * np.pi * 10 * t)
    + 5 * np.sin(2 * np.pi * 2 * t)
    + np.random.normal(0, 3, len(t))
)


# 2. Filtragem Digital (Notch 60 Hz + Passa-Banda 0.5 a 35 Hz)
def filter_eeg(data, fs):
  # Filtro Notch para ruído da rede elétrica (60 Hz)
  b_notch, a_notch = signal.iirnotch(w0=60.0, Q=30.0, fs=fs)
  data_notch = signal.filtfilt(b_notch, a_notch, data)

  # Filtro Passa-Banda Butterworth (0.5 a 35 Hz)
  b_band, a_band = signal.butter(N=4, Wn=[0.5, 35.0], btype='bandpass', fs=fs)
  data_filtered = signal.filtfilt(b_band, a_band, data_notch)

  return data_filtered


filtered_signal = filter_eeg(eeg_signal, fs)

# 3. Análise Espectral - Densidade Espectral de Potência (PSD) via Welch
freqs, psd = signal.welch(filtered_signal, fs=fs, nperseg=int(fs * 2))

# 4. Cálculo da Potência Absoluta por Faixa Clássica
bands = {
    'Delta': (0.5, 4.0),
    'Theta': (4.0, 8.0),
    'Alfa': (8.0, 13.0),
    'Beta': (13.0, 30.0),
}

band_powers = {}
for band, (f_min, f_max) in bands.items():
  idx = np.logical_and(freqs >= f_min, freqs <= f_max)
  # CORREÇÃO AQUI: Integração trapezoidal numérica int(PSD * df)
  # Em versões modernas do NumPy usa-se np.trapezoid (ou np.trapz em versões antigas)
  try:
    band_powers[band] = np.trapezoid(psd[idx], freqs[idx])
  except AttributeError:
    band_powers[band] = np.trapz(psd[idx], freqs[idx])

# Exibição dos resultados
print('=== Potência Absoluta por Banda (µV²) ===')
for band, power in band_powers.items():
  print(f' - {band}: {power:.2f} µV²')

# 5. Visualização do Espectro de Frequência
plt.figure(figsize=(8, 4))
plt.plot(freqs, psd, color='navy', lw=1.5)
plt.xlim(0, 35)
plt.xlabel('Frequência (Hz)')
plt.ylabel('Densidade Espectral de Potência (µV²/Hz)')
plt.title('Espectro de Frequência (FFT/Welch) - EEG')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
