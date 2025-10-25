import matplotlib.pyplot as plt
def plot_force_vs_voltage(df, save_path):
    plt.figure(figsize=(8,5))
    sc = plt.scatter(df['force_applied'], df['voltage_output'], c=df['frequency'], alpha=0.7)
    plt.colorbar(sc, label='Frequency (Hz)')
    plt.title('Force Applied vs Voltage Output (color=Frequency)')
    plt.xlabel('Force (N)')
    plt.ylabel('Voltage Output (V)')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
