import time
import redis


r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def get_user(user_id):
    key = f"user:{user_id}"
    value = r.get(key)
    if value is not None:
        return value + "（從 Redis 拿的）"
    time.sleep(2)
    value = f"使用者{user_id}"
    r.set(key, value, ex= 60)
    return value + "（慢慢查的）"

for i in range(2):
    start = time.time()
    print(get_user(1))
    print(f"花了 {time.time() - start:.2f} 秒")
    