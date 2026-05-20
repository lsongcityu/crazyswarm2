std_msgs/Header header  # Header including the ROS 2 timestamp when the log data was received
uint32 timestamp        # on-board timestamp from the STM32 (in ms)

# Typed log block: index i refers to the i-th variable in the log configuration (yaml vars order).
# kind[i] selects which array holds the sample for that variable:
#   0 = LOG_KIND_FLOAT32  -> use values[i]
#   1 = LOG_KIND_UINT32   -> use uint32_values[i] (e.g. packed quaternions, bitfields)
#   2 = LOG_KIND_INT32    -> use int32_values[i]
# If kinds is empty, clients should treat all entries as float32 in values[] (legacy).
uint8[] kinds
float32[] values
uint32[] uint32_values
int32[] int32_values
