def normalize_signal(x, clip_value=3.0, eps=1e-8):
   """
   Normalize a 1D sensor signal.
   - "Scaling" means subtract the mean and divide by the standard deviation.
   - "Clipping" means limiting extreme values to +/- clip_value.
   """
   n = len(x)
   if n == 0:
      return x
   s = 0.0
   count = 0
   for v in x:
      if v is None:
            continue
      s += v
      count += 1
   mean = s / count if count > 0 else 0.0
   s = 0.0
   count = 0
   for v in x:
      if v is None:
            continue
      d = v - mean
      s += d * d
      count += 1
   std = (s / count) ** 0.5 if count > 0 else 1.0
   y = []
   for v in x:
      if v is None:
            y.append(0.0)
            continue
      z = (v - mean) / (std + eps)
      if z > clip_value:
         z = clip_value
      elif z < -clip_value:
         z = -clip_value
      y.append(z)
   return y

if __name__ == "__main__":
    # Example input signal
    signal = [1.0, 2.0, 3.0, None, 4.0, 5.0, 100.0, -100.0]

    # Normalize the signal
    normalized_signal = normalize_signal(signal)

    # Print the result
    print("Original Signal:", signal)
    print("Normalized Signal:", normalized_signal)