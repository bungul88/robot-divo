from pid import PID


def test_proporsional():
    assert PID(kp=2.0).update(10, 0, 0.1) == 20.0


def test_integral_bertambah():
    pid = PID(kp=0.0, ki=1.0)
    pid.update(10, 0, 0.1)
    assert pid.update(10, 0, 0.1) == 2.0


def test_batas_keluaran():
    assert PID(kp=100.0, limit=50.0).update(10, 0, 0.1) == 50.0


def test_anti_windup():
    pid = PID(kp=0.0, ki=1.0, limit=5.0)
    for _ in range(100):
        pid.update(10, 0, 0.1)
    assert pid.integral == 5.0
