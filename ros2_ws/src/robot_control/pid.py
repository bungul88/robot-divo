class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, limit=100.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.limit = limit
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        self.integral += error * dt
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / dt
        self.prev_error = error
        output = self.kp * error + self.ki * self.integral + self.kd * derivative
        # anti-windup: batalkan integrasi saat keluaran jenuh searah error
        if abs(output) > self.limit and output * error > 0:
            self.integral -= error * dt
        return max(-self.limit, min(self.limit, output))
