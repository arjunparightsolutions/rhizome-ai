import psutil
import logging

class HardwareSensor:
    """
    Monitors CPU and RAM for the Logic Gate.
    """
    @staticmethod
    def get_metrics():
        try:
            cpu_usage = psutil.cpu_percent(interval=None)
            ram_usage = psutil.virtual_memory().percent
            
            # Temperature sensing (Cross-platform)
            # Sensors may not be available on Windows without special drivers
            temps = psutil.sensors_temperatures() if hasattr(psutil, "sensors_temperatures") else {}
            cpu_temp = 35.0  # Safe default on Windows if sensors are missing
            
            temp_keys = ["coretemp", "cpu_thermal", "k10temp", "acpitz", "pch_skylake"]
            for key in temp_keys:
                if key in temps and temps[key]:
                    cpu_temp = temps[key][0].current
                    break
            
            return {
                "cpu_usage": cpu_usage,
                "ram_usage": ram_usage,
                "cpu_temp": cpu_temp
            }
        except Exception as e:
            logging.error(f"Hardware sensor error: {e}")
            # Fallback values
            return {"cpu_usage": 0, "ram_usage": 0, "cpu_temp": 35.0}
