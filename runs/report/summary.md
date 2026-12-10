# IoE gated-agent experiments: results
## Detector (flow level, test split)
| setting | test_days | accuracy | benign_flow_fpr | detected_mitm | detected_dnp3_command | gamma | m | us_per_flow | detected_dnp3_recon | detected_iec_command | detected_iec_flood | detected_ddos | detected_web | detected_infiltration | detected_dos | detected_bruteforce | detected_bot |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dnp3-ldo | 2020-05-18_DNP3_Initialize_Data_Attack,2020-05-18_DNP3_MITM_DoS,2020-05-18_DNP3_Replay_Attack,2020-05-19_DNP3_Stop_Application_Attack | 0.388 | 0.003 | 0.550 | 0.005 | 0.500 | 1 | 15.302 |  |  |  |  |  |  |  |  |  |
| dnp3-random | 20% of blocks, all days | 0.969 | 0.014 | 1.000 | 0.949 | 0.990 | 1 | 9.477 | 1.000 |  |  |  |  |  |  |  |  |
| iecp-ldo | 2020-06-05_c_rd_na_1,2020-06-05_c_rd_na_1_DoS,2020-06-06_c_rp_na_1,2020-06-06_c_rp_na_1_DoS | 0.736 | 0.000 |  |  | 0.500 | 1 | 12.946 |  | 1.000 | 1.000 |  |  |  |  |  |  |
| iecp-random | 20% of blocks, all days | 0.789 | 0.000 |  |  | 0.500 | 1 | 11.664 |  | 1.000 | 1.000 |  |  |  |  |  |  |
| ldo | 2018-02-21,2018-02-23,2018-03-01 | 0.532 | 0.225 |  |  | 0.950 | 5 | 1.280 |  |  |  | 0.003 | 0.680 | 0.142 |  |  |  |
| random | 20% of blocks, all days | 0.981 | 0.008 |  |  | 0.700 | 30 | 1.270 |  |  |  | 1.000 | 0.961 | 0.158 | 1.000 | 1.000 | 0.999 |

## E1 placement (main configuration, Z=8)
| setting | k | policy | model | recall | recall_distributed | recall_localised | false_conf_per_zone_day | precision | llm_calls_per_hour | kbytes_per_hour | latency_p50_ms | latency_p95_ms | coverage | withdrawn_containments_per_zone_day |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dnp3-ldo | 2 | centralised | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 76.661 | 60.031 | 60.031 |  |  |
| dnp3-ldo | 2 | kNN (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | kNN causal (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | local-only | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 0.031 | 0.031 |  |  |
| dnp3-ldo | 2 | quorum | - | 0.062 | 0.070 | 0.000 | 0.000 | 1.000 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | quorum+kNN | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | quorum+rule | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | rule (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.073 | 0.069 | 0.103 | 0.000 | 1.000 | 18.489 | 16.833 | 781.308 | 823.528 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 781.308 | 823.528 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, causal retrieval | dsv4-flash | 0.095 | 0.094 | 0.103 | 0.000 | 1.000 | 10.514 | 10.344 | 706.102 | 773.274 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, zero-shot | dsv4-flash | 0.062 | 0.070 | 0.000 | 0.000 | 1.000 | 10.514 | 10.344 | 706.102 | 773.274 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), causal retrieval | dsv4-flash | 0.073 | 0.069 | 0.103 | 0.000 | 1.000 | 18.489 | 16.833 | 706.102 | 773.274 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 706.102 | 773.274 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | glm53-flash | 0.096 | 0.091 | 0.135 | 0.000 | 1.000 | 18.489 | 16.833 | 1834.832 | 5869.113 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), zero-shot | glm53-flash | 0.095 | 0.102 | 0.045 | 0.000 | 1.000 | 18.489 | 16.833 | 1834.832 | 5869.113 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, causal retrieval | glm53-flash | 0.104 | 0.100 | 0.135 | 0.000 | 1.000 | 10.514 | 10.344 | 1293.587 | 5559.343 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, zero-shot | glm53-flash | 0.100 | 0.106 | 0.045 | 0.000 | 1.000 | 10.514 | 10.344 | 1293.587 | 5559.343 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), causal retrieval | glm53-flash | 0.096 | 0.091 | 0.135 | 0.000 | 1.000 | 18.489 | 16.833 | 1293.587 | 5559.343 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), zero-shot | glm53-flash | 0.095 | 0.102 | 0.045 | 0.000 | 1.000 | 18.489 | 16.833 | 1293.587 | 5559.343 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.059 | 0.063 | 0.026 | 0.000 | 1.000 | 18.489 | 16.833 | 582.174 | 2065.157 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 18.489 | 16.833 | 582.174 | 2065.157 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, causal retrieval | gptoss-120b | 0.079 | 0.086 | 0.026 | 0.000 | 1.000 | 10.514 | 10.344 | 444.672 | 924.327 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 10.514 | 10.344 | 444.672 | 924.327 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), causal retrieval | gptoss-120b | 0.059 | 0.063 | 0.026 | 0.000 | 1.000 | 18.489 | 16.833 | 444.672 | 924.327 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 18.489 | 16.833 | 444.672 | 924.327 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 18.489 | 16.833 | 453.132 | 552.851 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 18.489 | 16.833 | 453.132 | 552.851 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 10.514 | 10.344 | 409.599 | 481.835 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 10.514 | 10.344 | 409.599 | 481.835 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 18.489 | 16.833 | 409.599 | 481.835 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 18.489 | 16.833 | 409.599 | 481.835 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.020 | 0.021 | 0.006 | 0.000 | 1.000 | 18.489 | 16.833 | 5084.308 | 6232.654 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), zero-shot | qwen38-27b | 0.015 | 0.017 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 5084.308 | 6232.654 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, causal retrieval | qwen38-27b | 0.064 | 0.071 | 0.006 | 0.000 | 1.000 | 10.514 | 10.344 | 4720.600 | 5846.129 | 1.000 | 0.000 |
| dnp3-ldo | 2 | gated LLM, zero-shot | qwen38-27b | 0.062 | 0.070 | 0.000 | 0.000 | 1.000 | 10.514 | 10.344 | 4720.600 | 5846.129 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), causal retrieval | qwen38-27b | 0.020 | 0.021 | 0.006 | 0.000 | 1.000 | 18.489 | 16.833 | 4720.600 | 5846.129 | 1.000 | 0.000 |
| dnp3-ldo | 2 | two-speed (proposed), zero-shot | qwen38-27b | 0.015 | 0.017 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 4720.600 | 5846.129 | 1.000 | 0.000 |
| dnp3-ldo | 2 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.073 | 0.070 | 0.103 | 0.000 | 1.000 | 55.468 |  |  |  | 1.000 | 0.000 |
| dnp3-ldo | 3 | centralised | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 76.661 | 60.031 | 60.031 |  |  |
| dnp3-ldo | 3 | kNN (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | kNN causal (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | local-only | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 0.031 | 0.031 |  |  |
| dnp3-ldo | 3 | quorum | - | 0.017 | 0.019 | 0.000 | 0.000 | 1.000 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | quorum+kNN | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | quorum+rule | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | rule (all alerts) | - | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 0.000 | 2.219 | 20.031 | 20.031 |  |  |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.073 | 0.069 | 0.103 | 0.000 | 1.000 | 18.489 | 16.833 | 781.308 | 823.528 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 781.308 | 823.528 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, causal retrieval | dsv4-flash | 0.076 | 0.073 | 0.103 | 0.000 | 1.000 | 16.314 | 15.043 | 736.180 | 783.484 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, zero-shot | dsv4-flash | 0.018 | 0.021 | 0.000 | 0.000 | 1.000 | 16.314 | 15.043 | 736.180 | 783.484 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), causal retrieval | dsv4-flash | 0.073 | 0.069 | 0.103 | 0.000 | 1.000 | 18.489 | 16.833 | 736.180 | 783.484 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 736.180 | 783.484 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | glm53-flash | 0.096 | 0.091 | 0.135 | 0.000 | 1.000 | 18.489 | 16.833 | 1834.832 | 5869.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), zero-shot | glm53-flash | 0.095 | 0.102 | 0.045 | 0.000 | 1.000 | 18.489 | 16.833 | 1834.832 | 5869.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, causal retrieval | glm53-flash | 0.096 | 0.091 | 0.135 | 0.000 | 1.000 | 16.314 | 15.043 | 1571.522 | 5829.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, zero-shot | glm53-flash | 0.096 | 0.102 | 0.045 | 0.000 | 1.000 | 16.314 | 15.043 | 1571.522 | 5829.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), causal retrieval | glm53-flash | 0.096 | 0.091 | 0.135 | 0.000 | 1.000 | 18.489 | 16.833 | 1571.522 | 5829.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), zero-shot | glm53-flash | 0.095 | 0.102 | 0.045 | 0.000 | 1.000 | 18.489 | 16.833 | 1571.522 | 5829.113 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.059 | 0.063 | 0.026 | 0.000 | 1.000 | 18.489 | 16.833 | 582.174 | 2065.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 18.489 | 16.833 | 582.174 | 2065.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, causal retrieval | gptoss-120b | 0.062 | 0.067 | 0.026 | 0.000 | 1.000 | 16.314 | 15.043 | 531.170 | 2025.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 16.314 | 15.043 | 531.170 | 2025.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), causal retrieval | gptoss-120b | 0.059 | 0.063 | 0.026 | 0.000 | 1.000 | 18.489 | 16.833 | 531.170 | 2025.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), zero-shot | gptoss-120b | 0.132 | 0.127 | 0.174 | 0.000 | 1.000 | 18.489 | 16.833 | 531.170 | 2025.157 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 18.489 | 16.833 | 453.132 | 552.851 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 18.489 | 16.833 | 453.132 | 552.851 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 16.314 | 15.043 | 412.846 | 511.755 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 16.314 | 15.043 | 412.846 | 511.755 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), causal retrieval | granite33-8b | 0.143 | 0.139 | 0.181 | 0.272 | 0.995 | 18.489 | 16.833 | 412.846 | 511.755 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), zero-shot | granite33-8b | 0.132 | 0.128 | 0.161 | 0.000 | 1.000 | 18.489 | 16.833 | 412.846 | 511.755 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.020 | 0.021 | 0.006 | 0.000 | 1.000 | 18.489 | 16.833 | 5084.308 | 6232.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), zero-shot | qwen38-27b | 0.015 | 0.017 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 5084.308 | 6232.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, causal retrieval | qwen38-27b | 0.023 | 0.025 | 0.006 | 0.000 | 1.000 | 16.314 | 15.043 | 5027.324 | 6192.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | gated LLM, zero-shot | qwen38-27b | 0.020 | 0.023 | 0.000 | 0.000 | 1.000 | 16.314 | 15.043 | 5027.324 | 6192.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), causal retrieval | qwen38-27b | 0.020 | 0.021 | 0.006 | 0.000 | 1.000 | 18.489 | 16.833 | 5027.324 | 6192.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | two-speed (proposed), zero-shot | qwen38-27b | 0.015 | 0.017 | 0.000 | 0.000 | 1.000 | 18.489 | 16.833 | 5027.324 | 6192.654 | 1.000 | 0.000 |
| dnp3-ldo | 3 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.073 | 0.070 | 0.103 | 0.000 | 1.000 | 55.468 |  |  |  | 1.000 | 0.000 |
| dnp3-random | 2 | centralised | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 308.584 | 60.038 | 60.038 |  |  |
| dnp3-random | 2 | kNN (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | kNN causal (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | local-only | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 0.038 | 0.038 |  |  |
| dnp3-random | 2 | quorum | - | 0.824 | 0.852 | 0.000 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | quorum+kNN | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | quorum+rule | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | rule (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.771 | 0.779 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 781.315 | 823.536 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), zero-shot | dsv4-flash | 0.251 | 0.260 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 781.315 | 823.536 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, causal retrieval | dsv4-flash | 0.862 | 0.874 | 0.526 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 702.374 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, zero-shot | dsv4-flash | 0.825 | 0.854 | 0.000 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 702.374 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), causal retrieval | dsv4-flash | 0.771 | 0.779 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 702.374 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), zero-shot | dsv4-flash | 0.251 | 0.260 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 702.374 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 206.875 | 248.756 | 1821.540 | 5869.121 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), zero-shot | glm53-flash | 0.810 | 0.823 | 0.421 | 0.000 | 1.000 | 206.875 | 248.756 | 1821.540 | 5869.121 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 1262.483 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, zero-shot | glm53-flash | 0.848 | 0.863 | 0.421 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 1262.483 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 1262.483 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), zero-shot | glm53-flash | 0.810 | 0.823 | 0.421 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 1262.483 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.825 | 0.836 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 582.182 | 2109.962 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), zero-shot | gptoss-120b | 0.741 | 0.747 | 0.579 | 0.000 | 1.000 | 206.875 | 248.756 | 582.182 | 2109.962 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, causal retrieval | gptoss-120b | 0.862 | 0.874 | 0.526 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 444.679 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, zero-shot | gptoss-120b | 0.861 | 0.870 | 0.579 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 444.679 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), causal retrieval | gptoss-120b | 0.825 | 0.836 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 444.679 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), zero-shot | gptoss-120b | 0.741 | 0.747 | 0.579 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 444.679 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 453.139 | 558.962 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 453.139 | 558.962 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 405.474 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 405.474 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 405.474 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 405.474 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 5084.315 | 6232.661 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), zero-shot | qwen38-27b | 0.773 | 0.799 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 5084.315 | 6232.661 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, causal retrieval | qwen38-27b | 0.862 | 0.874 | 0.526 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 4581.841 | 1.000 | 0.000 |
| dnp3-random | 2 | gated LLM, zero-shot | qwen38-27b | 0.829 | 0.858 | 0.000 | 0.000 | 1.000 | 11.250 | 33.013 | 20.038 | 4581.841 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), causal retrieval | qwen38-27b | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 4581.841 | 1.000 | 0.000 |
| dnp3-random | 2 | two-speed (proposed), zero-shot | qwen38-27b | 0.773 | 0.799 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 4581.841 | 1.000 | 0.000 |
| dnp3-random | 2 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 620.625 |  |  |  | 1.000 | 0.000 |
| dnp3-random | 3 | centralised | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 308.584 | 60.038 | 60.038 |  |  |
| dnp3-random | 3 | kNN (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | kNN causal (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | local-only | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 0.038 | 0.038 |  |  |
| dnp3-random | 3 | quorum | - | 0.796 | 0.823 | 0.000 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | quorum+kNN | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | quorum+rule | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | rule (all alerts) | - | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 0.000 | 24.825 | 20.038 | 20.038 |  |  |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.771 | 0.779 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 781.315 | 823.536 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), zero-shot | dsv4-flash | 0.251 | 0.260 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 781.315 | 823.536 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, causal retrieval | dsv4-flash | 0.845 | 0.856 | 0.526 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 736.187 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, zero-shot | dsv4-flash | 0.806 | 0.834 | 0.000 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 736.187 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), causal retrieval | dsv4-flash | 0.771 | 0.779 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 736.187 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), zero-shot | dsv4-flash | 0.251 | 0.260 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 736.187 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 206.875 | 248.756 | 1821.540 | 5869.121 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), zero-shot | glm53-flash | 0.810 | 0.823 | 0.421 | 0.000 | 1.000 | 206.875 | 248.756 | 1821.540 | 5869.121 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 1490.993 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, zero-shot | glm53-flash | 0.845 | 0.859 | 0.421 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 1490.993 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), causal retrieval | glm53-flash | 0.868 | 0.874 | 0.684 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 1490.993 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), zero-shot | glm53-flash | 0.810 | 0.823 | 0.421 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 1490.993 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.825 | 0.836 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 582.182 | 2109.962 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), zero-shot | gptoss-120b | 0.741 | 0.747 | 0.579 | 0.000 | 1.000 | 206.875 | 248.756 | 582.182 | 2109.962 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, causal retrieval | gptoss-120b | 0.845 | 0.856 | 0.526 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 531.178 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, zero-shot | gptoss-120b | 0.856 | 0.866 | 0.579 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 531.178 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), causal retrieval | gptoss-120b | 0.825 | 0.836 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 531.178 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), zero-shot | gptoss-120b | 0.741 | 0.747 | 0.579 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 531.178 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 453.139 | 558.962 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 453.139 | 558.962 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 412.832 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 412.832 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), causal retrieval | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 412.832 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), zero-shot | granite33-8b | 0.871 | 0.874 | 0.789 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 412.832 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 5084.315 | 6232.661 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), zero-shot | qwen38-27b | 0.773 | 0.799 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 5084.315 | 6232.661 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, causal retrieval | qwen38-27b | 0.845 | 0.856 | 0.526 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 4887.482 | 1.000 | 0.000 |
| dnp3-random | 3 | gated LLM, zero-shot | qwen38-27b | 0.810 | 0.838 | 0.000 | 0.000 | 1.000 | 17.917 | 38.125 | 20.038 | 4887.482 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), causal retrieval | qwen38-27b | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 4887.482 | 1.000 | 0.000 |
| dnp3-random | 3 | two-speed (proposed), zero-shot | qwen38-27b | 0.773 | 0.799 | 0.000 | 0.000 | 1.000 | 206.875 | 248.756 | 20.038 | 4887.482 | 1.000 | 0.000 |
| dnp3-random | 3 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.774 | 0.782 | 0.526 | 0.000 | 1.000 | 620.625 |  |  |  | 1.000 | 0.000 |
| iecp-ldo | 2 | centralised | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 200.477 | 60.013 | 60.013 |  |  |
| iecp-ldo | 2 | kNN (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 2 | kNN causal (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 2 | local-only | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 0.013 | 0.013 |  |  |
| iecp-ldo | 2 | quorum | - | 0.919 | 0.920 | 0.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 2 | quorum+kNN | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 2 | quorum+rule | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 2 | rule (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | centralised | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 200.477 | 60.013 | 60.013 |  |  |
| iecp-ldo | 3 | kNN (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | kNN causal (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | local-only | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 0.013 | 0.013 |  |  |
| iecp-ldo | 3 | quorum | - | 0.815 | 0.816 | 0.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | quorum+kNN | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | quorum+rule | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-ldo | 3 | rule (all alerts) | - | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 0.000 | 40.492 | 20.013 | 20.013 |  |  |
| iecp-random | 2 | centralised | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 180.198 | 60.012 | 60.012 |  |  |
| iecp-random | 2 | kNN (all alerts) | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | kNN causal (all alerts) | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | local-only | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 0.012 | 0.012 |  |  |
| iecp-random | 2 | quorum | - | 0.922 | 0.934 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | quorum+kNN | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | quorum+rule | - | 0.927 | 0.939 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | rule (all alerts) | - | 0.117 | 0.119 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.966 | 0.966 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 758.641 | 818.584 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 758.641 | 818.584 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, causal retrieval | dsv4-flash | 0.986 | 0.986 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 690.300 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, zero-shot | dsv4-flash | 0.922 | 0.934 | 0.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 690.300 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), causal retrieval | dsv4-flash | 0.966 | 0.966 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 690.300 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 690.300 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 4062.745 | 7649.623 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), zero-shot | glm53-flash | 0.666 | 0.671 | 0.286 | 0.000 | 1.000 | 290.769 | 346.440 | 4062.745 | 7649.623 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 3355.449 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, zero-shot | glm53-flash | 0.963 | 0.972 | 0.286 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 3355.449 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 3355.449 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), zero-shot | glm53-flash | 0.666 | 0.671 | 0.286 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 3355.449 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.964 | 0.964 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 601.375 | 1488.029 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), zero-shot | gptoss-120b | 0.714 | 0.722 | 0.114 | 0.000 | 1.000 | 290.769 | 346.440 | 601.375 | 1488.029 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, causal retrieval | gptoss-120b | 0.985 | 0.985 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 499.397 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, zero-shot | gptoss-120b | 0.953 | 0.964 | 0.114 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 499.397 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), causal retrieval | gptoss-120b | 0.964 | 0.964 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 499.397 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), zero-shot | gptoss-120b | 0.714 | 0.722 | 0.114 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 499.397 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 512.512 | 565.218 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), zero-shot | granite33-8b | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 512.512 | 565.218 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 455.378 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, zero-shot | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 455.378 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 455.378 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), zero-shot | granite33-8b | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 455.378 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.956 | 0.955 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 6548.996 | 7348.853 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), zero-shot | qwen38-27b | 0.094 | 0.096 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 6548.996 | 7348.853 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, causal retrieval | qwen38-27b | 0.985 | 0.984 | 1.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 6160.341 | 1.000 | 0.000 |
| iecp-random | 2 | gated LLM, zero-shot | qwen38-27b | 0.923 | 0.935 | 0.000 | 0.000 | 1.000 | 19.320 | 54.384 | 20.012 | 6160.341 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), causal retrieval | qwen38-27b | 0.956 | 0.955 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 6160.341 | 1.000 | 0.000 |
| iecp-random | 2 | two-speed (proposed), zero-shot | qwen38-27b | 0.094 | 0.096 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 6160.341 | 1.000 | 0.000 |
| iecp-random | 2 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.969 | 0.969 | 1.000 | 0.000 | 1.000 | 872.308 |  |  |  | 1.000 | 0.000 |
| iecp-random | 3 | centralised | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 180.198 | 60.012 | 60.012 |  |  |
| iecp-random | 3 | kNN (all alerts) | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | kNN causal (all alerts) | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | local-only | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 0.012 | 0.012 |  |  |
| iecp-random | 3 | quorum | - | 0.803 | 0.814 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | quorum+kNN | - | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | quorum+rule | - | 0.817 | 0.828 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | rule (all alerts) | - | 0.117 | 0.119 | 0.000 | 0.000 | 1.000 | 0.000 | 34.892 | 20.012 | 20.012 |  |  |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.966 | 0.966 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 758.641 | 818.584 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 758.641 | 818.584 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, causal retrieval | dsv4-flash | 0.977 | 0.977 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 738.248 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, zero-shot | dsv4-flash | 0.803 | 0.814 | 0.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 738.248 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), causal retrieval | dsv4-flash | 0.966 | 0.966 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 738.248 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), zero-shot | dsv4-flash | 0.004 | 0.004 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 738.248 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 4062.745 | 7649.623 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), zero-shot | glm53-flash | 0.666 | 0.671 | 0.286 | 0.000 | 1.000 | 290.769 | 346.440 | 4062.745 | 7649.623 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 4864.925 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, zero-shot | glm53-flash | 0.937 | 0.945 | 0.286 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 4864.925 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), causal retrieval | glm53-flash | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 4864.925 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), zero-shot | glm53-flash | 0.666 | 0.671 | 0.286 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 4864.925 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.964 | 0.964 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 601.375 | 1488.029 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), zero-shot | gptoss-120b | 0.714 | 0.722 | 0.114 | 0.000 | 1.000 | 290.769 | 346.440 | 601.375 | 1488.029 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, causal retrieval | gptoss-120b | 0.978 | 0.977 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 693.523 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, zero-shot | gptoss-120b | 0.909 | 0.919 | 0.114 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 693.523 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), causal retrieval | gptoss-120b | 0.964 | 0.964 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 693.523 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), zero-shot | gptoss-120b | 0.714 | 0.722 | 0.114 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 693.523 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 512.512 | 565.218 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), zero-shot | granite33-8b | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 512.512 | 565.218 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 490.343 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, zero-shot | granite33-8b | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 490.343 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), causal retrieval | granite33-8b | 0.988 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 490.343 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), zero-shot | granite33-8b | 0.987 | 0.987 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 490.343 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.956 | 0.955 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 6548.996 | 7348.853 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), zero-shot | qwen38-27b | 0.094 | 0.096 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 6548.996 | 7348.853 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, causal retrieval | qwen38-27b | 0.974 | 0.973 | 1.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 6931.912 | 1.000 | 0.000 |
| iecp-random | 3 | gated LLM, zero-shot | qwen38-27b | 0.813 | 0.823 | 0.000 | 0.000 | 1.000 | 54.311 | 89.911 | 20.012 | 6931.912 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), causal retrieval | qwen38-27b | 0.956 | 0.955 | 1.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 6931.912 | 1.000 | 0.000 |
| iecp-random | 3 | two-speed (proposed), zero-shot | qwen38-27b | 0.094 | 0.096 | 0.000 | 0.000 | 1.000 | 290.769 | 346.440 | 20.012 | 6931.912 | 1.000 | 0.000 |
| iecp-random | 3 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.969 | 0.969 | 1.000 | 0.000 | 1.000 | 872.308 |  |  |  | 1.000 | 0.000 |
| ldo | 2 | centralised | - | 0.555 | 0.893 | 0.286 | 8.222 | 0.851 | 0.000 | 41145.347 | 60.156 | 60.156 |  |  |
| ldo | 2 | kNN (all alerts) | - | 0.408 | 0.592 | 0.263 | 0.444 | 0.987 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | kNN causal (all alerts) | - | 0.408 | 0.592 | 0.263 | 0.444 | 0.987 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | local-only | - | 0.555 | 0.893 | 0.286 | 8.222 | 0.851 | 0.000 | 1.383 | 0.156 | 0.156 |  |  |
| ldo | 2 | quorum | - | 0.395 | 0.888 | 0.005 | 7.778 | 0.812 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | quorum+kNN | - | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | quorum+rule | - | 0.398 | 0.893 | 0.005 | 7.778 | 0.813 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | rule (all alerts) | - | 0.395 | 0.893 | 0.000 | 7.556 | 0.816 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 2 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.416 | 0.604 | 0.268 | 4.667 | 0.883 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), retrieval | dsv4-flash | 0.416 | 0.609 | 0.263 | 5.111 | 0.874 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), zero-shot | dsv4-flash | 0.293 | 0.598 | 0.052 | 7.333 | 0.772 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | gated LLM, causal retrieval | dsv4-flash | 0.545 | 0.893 | 0.268 | 7.778 | 0.856 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, retrieval | dsv4-flash | 0.542 | 0.893 | 0.263 | 7.778 | 0.855 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, zero-shot | dsv4-flash | 0.424 | 0.893 | 0.052 | 8.000 | 0.818 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), causal retrieval | dsv4-flash | 0.416 | 0.604 | 0.268 | 4.667 | 0.883 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 3.111 |
| ldo | 2 | two-speed (proposed), retrieval | dsv4-flash | 0.416 | 0.609 | 0.263 | 5.111 | 0.874 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 2.667 |
| ldo | 2 | two-speed (proposed), zero-shot | dsv4-flash | 0.293 | 0.598 | 0.052 | 7.333 | 0.772 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.667 |
| ldo | 2 | central LLM (all alerts), causal retrieval | glm53-flash | 0.539 | 0.876 | 0.272 | 7.778 | 0.855 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), retrieval | glm53-flash | 0.547 | 0.882 | 0.282 | 7.778 | 0.857 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | gated LLM, causal retrieval | glm53-flash | 0.547 | 0.893 | 0.272 | 7.778 | 0.857 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, retrieval | glm53-flash | 0.552 | 0.893 | 0.282 | 7.778 | 0.858 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), causal retrieval | glm53-flash | 0.539 | 0.876 | 0.272 | 7.778 | 0.855 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), retrieval | glm53-flash | 0.547 | 0.882 | 0.282 | 7.778 | 0.857 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.497 | 0.799 | 0.258 | 6.889 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), retrieval | gptoss-120b | 0.492 | 0.793 | 0.254 | 7.111 | 0.855 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), zero-shot | gptoss-120b | 0.458 | 0.870 | 0.131 | 7.778 | 0.833 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | gated LLM, causal retrieval | gptoss-120b | 0.537 | 0.888 | 0.258 | 7.778 | 0.854 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, retrieval | gptoss-120b | 0.537 | 0.893 | 0.254 | 7.778 | 0.854 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, zero-shot | gptoss-120b | 0.469 | 0.893 | 0.131 | 8.000 | 0.833 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), causal retrieval | gptoss-120b | 0.497 | 0.799 | 0.258 | 6.889 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.889 |
| ldo | 2 | two-speed (proposed), retrieval | gptoss-120b | 0.492 | 0.793 | 0.254 | 7.111 | 0.855 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.667 |
| ldo | 2 | two-speed (proposed), zero-shot | gptoss-120b | 0.458 | 0.870 | 0.131 | 7.778 | 0.833 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 2 | central LLM (all alerts), causal retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | gated LLM, causal retrieval | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, retrieval | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), causal retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 2 | two-speed (proposed), retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 2 | two-speed (proposed), zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 2 | gated LLM, causal retrieval | qwen38-27b | 0.545 | 0.893 | 0.268 | 7.778 | 0.856 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, retrieval | qwen38-27b | 0.545 | 0.893 | 0.268 | 7.778 | 0.856 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | gated LLM, zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 2.917 | 4.219 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | two-speed (proposed), causal retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.444 |
| ldo | 2 | two-speed (proposed), retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.444 |
| ldo | 2 | two-speed (proposed), zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 2 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.534 | 0.870 | 0.268 | 7.333 | 0.861 | 34.583 |  |  |  | 1.000 | 0.444 |
| ldo | 2 | central LLM (all alerts), retrieval | vote: GLM+Qwen+DeepSeek | 0.537 | 0.876 | 0.268 | 7.333 | 0.861 | 34.583 |  |  |  | 1.000 | 0.444 |
| ldo | 3 | centralised | - | 0.555 | 0.893 | 0.286 | 8.222 | 0.851 | 0.000 | 41145.347 | 60.156 | 60.156 |  |  |
| ldo | 3 | kNN (all alerts) | - | 0.408 | 0.592 | 0.263 | 0.444 | 0.987 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | kNN causal (all alerts) | - | 0.408 | 0.592 | 0.263 | 0.444 | 0.987 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | local-only | - | 0.555 | 0.893 | 0.286 | 8.222 | 0.851 | 0.000 | 1.383 | 0.156 | 0.156 |  |  |
| ldo | 3 | quorum | - | 0.361 | 0.817 | 0.000 | 7.556 | 0.802 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | quorum+kNN | - | 0.542 | 0.893 | 0.263 | 8.000 | 0.852 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | quorum+rule | - | 0.395 | 0.893 | 0.000 | 7.556 | 0.816 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | rule (all alerts) | - | 0.395 | 0.893 | 0.000 | 7.556 | 0.816 | 0.000 | 1.383 | 20.156 | 20.156 |  |  |
| ldo | 3 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.416 | 0.604 | 0.268 | 4.667 | 0.883 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), retrieval | dsv4-flash | 0.416 | 0.609 | 0.263 | 5.111 | 0.874 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), zero-shot | dsv4-flash | 0.293 | 0.598 | 0.052 | 7.333 | 0.772 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | gated LLM, causal retrieval | dsv4-flash | 0.542 | 0.888 | 0.268 | 7.556 | 0.859 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, retrieval | dsv4-flash | 0.539 | 0.888 | 0.263 | 7.556 | 0.858 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, zero-shot | dsv4-flash | 0.401 | 0.840 | 0.052 | 8.000 | 0.810 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), causal retrieval | dsv4-flash | 0.416 | 0.604 | 0.268 | 4.667 | 0.883 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 2.889 |
| ldo | 3 | two-speed (proposed), retrieval | dsv4-flash | 0.416 | 0.609 | 0.263 | 5.111 | 0.874 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 2.444 |
| ldo | 3 | two-speed (proposed), zero-shot | dsv4-flash | 0.293 | 0.598 | 0.052 | 7.333 | 0.772 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.667 |
| ldo | 3 | central LLM (all alerts), causal retrieval | glm53-flash | 0.539 | 0.876 | 0.272 | 7.778 | 0.855 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), retrieval | glm53-flash | 0.547 | 0.882 | 0.282 | 7.778 | 0.857 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | gated LLM, causal retrieval | glm53-flash | 0.547 | 0.893 | 0.272 | 7.778 | 0.857 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, retrieval | glm53-flash | 0.552 | 0.893 | 0.282 | 7.778 | 0.858 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), causal retrieval | glm53-flash | 0.539 | 0.876 | 0.272 | 7.778 | 0.855 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), retrieval | glm53-flash | 0.547 | 0.882 | 0.282 | 7.778 | 0.857 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), zero-shot | glm53-flash | 0.550 | 0.893 | 0.277 | 8.222 | 0.850 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.497 | 0.799 | 0.258 | 6.889 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), retrieval | gptoss-120b | 0.492 | 0.793 | 0.254 | 7.111 | 0.855 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), zero-shot | gptoss-120b | 0.458 | 0.870 | 0.131 | 7.778 | 0.833 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | gated LLM, causal retrieval | gptoss-120b | 0.524 | 0.858 | 0.258 | 7.778 | 0.851 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, retrieval | gptoss-120b | 0.524 | 0.864 | 0.254 | 7.778 | 0.851 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, zero-shot | gptoss-120b | 0.463 | 0.882 | 0.131 | 8.000 | 0.831 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), causal retrieval | gptoss-120b | 0.497 | 0.799 | 0.258 | 6.889 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.889 |
| ldo | 3 | two-speed (proposed), retrieval | gptoss-120b | 0.492 | 0.793 | 0.254 | 7.111 | 0.855 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.667 |
| ldo | 3 | two-speed (proposed), zero-shot | gptoss-120b | 0.458 | 0.870 | 0.131 | 7.778 | 0.833 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 3 | central LLM (all alerts), causal retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | gated LLM, causal retrieval | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, retrieval | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), causal retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 3 | two-speed (proposed), retrieval | granite33-8b | 0.508 | 0.817 | 0.263 | 8.000 | 0.843 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 3 | two-speed (proposed), zero-shot | granite33-8b | 0.542 | 0.893 | 0.263 | 8.222 | 0.848 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 11.528 | 12.069 |  |  | 1.000 | 0.000 |
| ldo | 3 | gated LLM, causal retrieval | qwen38-27b | 0.539 | 0.882 | 0.268 | 7.556 | 0.858 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, retrieval | qwen38-27b | 0.539 | 0.882 | 0.268 | 7.556 | 0.858 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | gated LLM, zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 3.565 | 4.794 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | two-speed (proposed), causal retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 3 | two-speed (proposed), retrieval | qwen38-27b | 0.531 | 0.864 | 0.268 | 7.333 | 0.860 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.222 |
| ldo | 3 | two-speed (proposed), zero-shot | qwen38-27b | 0.516 | 0.893 | 0.216 | 8.000 | 0.845 | 11.528 | 12.069 | 20.156 | 20.156 | 1.000 | 0.000 |
| ldo | 3 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.534 | 0.870 | 0.268 | 7.333 | 0.861 | 34.583 |  |  |  | 1.000 | 0.222 |
| ldo | 3 | central LLM (all alerts), retrieval | vote: GLM+Qwen+DeepSeek | 0.537 | 0.876 | 0.268 | 7.333 | 0.861 | 34.583 |  |  |  | 1.000 | 0.222 |
| random | 2 | centralised | - | 0.742 | 0.802 | 0.529 | 16.360 | 0.870 | 0.000 | 76975.072 | 60.279 | 60.279 |  |  |
| random | 2 | kNN (all alerts) | - | 0.660 | 0.756 | 0.317 | 2.161 | 0.978 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | kNN causal (all alerts) | - | 0.704 | 0.802 | 0.356 | 10.495 | 0.908 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | local-only | - | 0.742 | 0.802 | 0.529 | 16.360 | 0.870 | 0.000 | 3.141 | 0.279 | 0.279 |  |  |
| random | 2 | quorum | - | 0.618 | 0.764 | 0.096 | 7.408 | 0.925 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | quorum+kNN | - | 0.688 | 0.764 | 0.413 | 9.569 | 0.914 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | quorum+rule | - | 0.681 | 0.783 | 0.317 | 7.408 | 0.931 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | rule (all alerts) | - | 0.654 | 0.775 | 0.221 | 0.000 | 1.000 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 2 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.660 | 0.759 | 0.308 | 3.395 | 0.966 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), retrieval | dsv4-flash | 0.681 | 0.769 | 0.365 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), zero-shot | dsv4-flash | 0.526 | 0.566 | 0.385 | 5.248 | 0.937 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | gated LLM, causal retrieval | dsv4-flash | 0.683 | 0.764 | 0.394 | 7.408 | 0.931 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, retrieval | dsv4-flash | 0.692 | 0.769 | 0.413 | 7.408 | 0.932 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, zero-shot | dsv4-flash | 0.704 | 0.783 | 0.423 | 7.408 | 0.933 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), causal retrieval | dsv4-flash | 0.660 | 0.759 | 0.308 | 3.395 | 0.966 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 4.013 |
| random | 2 | two-speed (proposed), retrieval | dsv4-flash | 0.681 | 0.769 | 0.365 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 7.408 |
| random | 2 | two-speed (proposed), zero-shot | dsv4-flash | 0.526 | 0.566 | 0.385 | 5.248 | 0.937 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 2.161 |
| random | 2 | central LLM (all alerts), causal retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 5.248 | 0.953 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | gated LLM, causal retrieval | glm53-flash | 0.736 | 0.802 | 0.500 | 7.717 | 0.934 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, retrieval | glm53-flash | 0.732 | 0.802 | 0.481 | 7.408 | 0.936 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), causal retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 5.248 | 0.953 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 2.469 |
| random | 2 | two-speed (proposed), retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 7.408 |
| random | 2 | two-speed (proposed), zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.671 | 0.759 | 0.356 | 5.556 | 0.947 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), retrieval | gptoss-120b | 0.700 | 0.796 | 0.356 | 2.161 | 0.979 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), zero-shot | gptoss-120b | 0.717 | 0.794 | 0.442 | 10.186 | 0.912 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | gated LLM, causal retrieval | gptoss-120b | 0.683 | 0.764 | 0.394 | 7.717 | 0.929 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, retrieval | gptoss-120b | 0.713 | 0.796 | 0.413 | 8.026 | 0.929 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, zero-shot | gptoss-120b | 0.719 | 0.796 | 0.442 | 10.186 | 0.912 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), causal retrieval | gptoss-120b | 0.671 | 0.759 | 0.356 | 5.556 | 0.947 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 2.161 |
| random | 2 | two-speed (proposed), retrieval | gptoss-120b | 0.700 | 0.796 | 0.356 | 2.161 | 0.979 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 5.865 |
| random | 2 | two-speed (proposed), zero-shot | gptoss-120b | 0.717 | 0.794 | 0.442 | 10.186 | 0.912 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), causal retrieval | granite33-8b | 0.732 | 0.802 | 0.481 | 11.730 | 0.902 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | gated LLM, causal retrieval | granite33-8b | 0.740 | 0.802 | 0.519 | 12.347 | 0.898 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), causal retrieval | granite33-8b | 0.732 | 0.802 | 0.481 | 11.730 | 0.902 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.617 |
| random | 2 | two-speed (proposed), retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), retrieval | qwen38-27b | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 2 | gated LLM, causal retrieval | qwen38-27b | 0.688 | 0.767 | 0.404 | 7.408 | 0.932 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, retrieval | qwen38-27b | 0.715 | 0.799 | 0.413 | 7.408 | 0.934 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | gated LLM, zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 5.659 | 8.630 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | two-speed (proposed), causal retrieval | qwen38-27b | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 2.469 |
| random | 2 | two-speed (proposed), retrieval | qwen38-27b | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 7.408 |
| random | 2 | two-speed (proposed), zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 2 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 78.521 |  |  |  | 1.000 | 2.469 |
| random | 2 | central LLM (all alerts), retrieval | vote: GLM+Qwen+DeepSeek | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 78.521 |  |  |  | 1.000 | 7.408 |
| random | 3 | centralised | - | 0.742 | 0.802 | 0.529 | 16.360 | 0.870 | 0.000 | 76975.072 | 60.279 | 60.279 |  |  |
| random | 3 | kNN (all alerts) | - | 0.660 | 0.756 | 0.317 | 2.161 | 0.978 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | kNN causal (all alerts) | - | 0.704 | 0.802 | 0.356 | 10.495 | 0.908 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | local-only | - | 0.742 | 0.802 | 0.529 | 16.360 | 0.870 | 0.000 | 3.141 | 0.279 | 0.279 |  |  |
| random | 3 | quorum | - | 0.608 | 0.764 | 0.048 | 5.865 | 0.939 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | quorum+kNN | - | 0.677 | 0.764 | 0.365 | 8.026 | 0.926 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | quorum+rule | - | 0.671 | 0.783 | 0.269 | 5.865 | 0.944 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | rule (all alerts) | - | 0.654 | 0.775 | 0.221 | 0.000 | 1.000 | 0.000 | 3.141 | 20.279 | 20.279 |  |  |
| random | 3 | central LLM (all alerts), causal retrieval | dsv4-flash | 0.660 | 0.759 | 0.308 | 3.395 | 0.966 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), retrieval | dsv4-flash | 0.681 | 0.769 | 0.365 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), zero-shot | dsv4-flash | 0.526 | 0.566 | 0.385 | 5.248 | 0.937 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | gated LLM, causal retrieval | dsv4-flash | 0.673 | 0.764 | 0.346 | 5.865 | 0.944 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, retrieval | dsv4-flash | 0.688 | 0.769 | 0.394 | 5.865 | 0.945 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, zero-shot | dsv4-flash | 0.696 | 0.783 | 0.385 | 5.865 | 0.946 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), causal retrieval | dsv4-flash | 0.660 | 0.759 | 0.308 | 3.395 | 0.966 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 2.469 |
| random | 3 | two-speed (proposed), retrieval | dsv4-flash | 0.681 | 0.769 | 0.365 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 5.865 |
| random | 3 | two-speed (proposed), zero-shot | dsv4-flash | 0.526 | 0.566 | 0.385 | 5.248 | 0.937 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.617 |
| random | 3 | central LLM (all alerts), causal retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 5.248 | 0.953 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | gated LLM, causal retrieval | glm53-flash | 0.725 | 0.802 | 0.452 | 6.174 | 0.945 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, retrieval | glm53-flash | 0.730 | 0.802 | 0.471 | 5.865 | 0.948 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), causal retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 5.248 | 0.953 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.926 |
| random | 3 | two-speed (proposed), retrieval | glm53-flash | 0.723 | 0.802 | 0.442 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 5.865 |
| random | 3 | two-speed (proposed), zero-shot | glm53-flash | 0.738 | 0.802 | 0.510 | 12.656 | 0.896 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), causal retrieval | gptoss-120b | 0.671 | 0.759 | 0.356 | 5.556 | 0.947 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), retrieval | gptoss-120b | 0.700 | 0.796 | 0.356 | 2.161 | 0.979 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), zero-shot | gptoss-120b | 0.717 | 0.794 | 0.442 | 10.186 | 0.912 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | gated LLM, causal retrieval | gptoss-120b | 0.675 | 0.764 | 0.356 | 6.482 | 0.939 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, retrieval | gptoss-120b | 0.706 | 0.796 | 0.385 | 6.791 | 0.939 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, zero-shot | gptoss-120b | 0.719 | 0.796 | 0.442 | 10.186 | 0.912 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), causal retrieval | gptoss-120b | 0.671 | 0.759 | 0.356 | 5.556 | 0.947 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.926 |
| random | 3 | two-speed (proposed), retrieval | gptoss-120b | 0.700 | 0.796 | 0.356 | 2.161 | 0.979 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 4.630 |
| random | 3 | two-speed (proposed), zero-shot | gptoss-120b | 0.717 | 0.794 | 0.442 | 10.186 | 0.912 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), causal retrieval | granite33-8b | 0.732 | 0.802 | 0.481 | 11.730 | 0.902 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | gated LLM, causal retrieval | granite33-8b | 0.732 | 0.802 | 0.481 | 11.730 | 0.902 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), causal retrieval | granite33-8b | 0.732 | 0.802 | 0.481 | 11.730 | 0.902 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), retrieval | granite33-8b | 0.742 | 0.802 | 0.529 | 12.656 | 0.896 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), zero-shot | granite33-8b | 0.742 | 0.802 | 0.529 | 14.508 | 0.883 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), causal retrieval | qwen38-27b | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), retrieval | qwen38-27b | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 26.174 | 28.468 |  |  | 1.000 | 0.000 |
| random | 3 | gated LLM, causal retrieval | qwen38-27b | 0.677 | 0.767 | 0.356 | 5.865 | 0.944 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, retrieval | qwen38-27b | 0.713 | 0.799 | 0.404 | 5.865 | 0.947 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | gated LLM, zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 6.302 | 9.276 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | two-speed (proposed), causal retrieval | qwen38-27b | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.926 |
| random | 3 | two-speed (proposed), retrieval | qwen38-27b | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 5.865 |
| random | 3 | two-speed (proposed), zero-shot | qwen38-27b | 0.721 | 0.802 | 0.433 | 9.878 | 0.915 | 26.174 | 28.468 | 20.279 | 20.279 | 1.000 | 0.000 |
| random | 3 | central LLM (all alerts), causal retrieval | vote: GLM+Qwen+DeepSeek | 0.675 | 0.767 | 0.346 | 4.939 | 0.953 | 78.521 |  |  |  | 1.000 | 0.926 |
| random | 3 | central LLM (all alerts), retrieval | vote: GLM+Qwen+DeepSeek | 0.706 | 0.799 | 0.375 | 0.000 | 1.000 | 78.521 |  |  |  | 1.000 | 5.865 |

## E1 sweep over zones (mean and sd over seeds, non-LLM policies)
| setting | benign_assign | k | Z | policy | recall | recall_sd | false_conf_per_zone_day | fc_sd |
|---|---|---|---|---|---|---|---|---|
| dnp3-ldo | entity | 2 | 8 | kNN (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 2 | 8 | kNN causal (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 2 | 8 | local-only | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 2 | 8 | quorum | 0.062 |  | 0.000 |  |
| dnp3-ldo | entity | 2 | 8 | quorum+kNN | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 2 | 8 | quorum+rule | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 2 | 8 | rule (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | kNN (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | kNN causal (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | local-only | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | quorum | 0.017 |  | 0.000 |  |
| dnp3-ldo | entity | 3 | 8 | quorum+kNN | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | quorum+rule | 0.143 |  | 0.272 |  |
| dnp3-ldo | entity | 3 | 8 | rule (all alerts) | 0.143 |  | 0.272 |  |
| dnp3-random | entity | 2 | 8 | kNN (all alerts) | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | kNN causal (all alerts) | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | local-only | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | quorum | 0.824 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | quorum+kNN | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | quorum+rule | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 2 | 8 | rule (all alerts) | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | kNN (all alerts) | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | kNN causal (all alerts) | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | local-only | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | quorum | 0.796 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | quorum+kNN | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | quorum+rule | 0.871 |  | 0.000 |  |
| dnp3-random | entity | 3 | 8 | rule (all alerts) | 0.871 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | kNN (all alerts) | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | kNN causal (all alerts) | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | local-only | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | quorum | 0.919 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | quorum+kNN | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | quorum+rule | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 2 | 7 | rule (all alerts) | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | kNN (all alerts) | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | kNN causal (all alerts) | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | local-only | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | quorum | 0.815 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | quorum+kNN | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | quorum+rule | 0.986 |  | 0.000 |  |
| iecp-ldo | entity | 3 | 7 | rule (all alerts) | 0.986 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | kNN (all alerts) | 0.988 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | kNN causal (all alerts) | 0.988 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | local-only | 0.988 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | quorum | 0.922 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | quorum+kNN | 0.988 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | quorum+rule | 0.927 |  | 0.000 |  |
| iecp-random | entity | 2 | 7 | rule (all alerts) | 0.117 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | kNN (all alerts) | 0.988 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | kNN causal (all alerts) | 0.988 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | local-only | 0.988 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | quorum | 0.803 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | quorum+kNN | 0.988 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | quorum+rule | 0.817 |  | 0.000 |  |
| iecp-random | entity | 3 | 7 | rule (all alerts) | 0.117 |  | 0.000 |  |
| ldo | fingerprint | 2 | 3 | kNN (all alerts) | 0.416 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 2 | 3 | kNN causal (all alerts) | 0.416 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 2 | 3 | local-only | 0.556 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 2 | 3 | quorum | 0.402 | 0.003 | 0.494 | 0.428 |
| ldo | fingerprint | 2 | 3 | quorum+kNN | 0.548 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 2 | 3 | quorum+rule | 0.403 | 0.002 | 0.617 | 0.214 |
| ldo | fingerprint | 2 | 3 | rule (all alerts) | 0.402 | 0.002 | 0.123 | 0.214 |
| ldo | fingerprint | 2 | 5 | kNN (all alerts) | 0.410 | 0.002 | 0.667 | 0.222 |
| ldo | fingerprint | 2 | 5 | kNN causal (all alerts) | 0.410 | 0.002 | 0.667 | 0.222 |
| ldo | fingerprint | 2 | 5 | local-only | 0.553 | 0.002 | 8.370 | 0.128 |
| ldo | fingerprint | 2 | 5 | quorum | 0.398 | 0.003 | 7.852 | 0.128 |
| ldo | fingerprint | 2 | 5 | quorum+kNN | 0.543 | 0.001 | 8.370 | 0.128 |
| ldo | fingerprint | 2 | 5 | quorum+rule | 0.401 | 0.003 | 7.926 | 0.128 |
| ldo | fingerprint | 2 | 5 | rule (all alerts) | 0.397 | 0.002 | 7.630 | 0.128 |
| ldo | fingerprint | 2 | 7 | kNN (all alerts) | 0.408 | 0.002 | 0.370 | 0.092 |
| ldo | fingerprint | 2 | 7 | kNN causal (all alerts) | 0.408 | 0.002 | 0.370 | 0.092 |
| ldo | fingerprint | 2 | 7 | local-only | 0.550 | 0.000 | 11.217 | 0.092 |
| ldo | fingerprint | 2 | 7 | quorum | 0.397 | 0.002 | 11.058 | 0.183 |
| ldo | fingerprint | 2 | 7 | quorum+kNN | 0.541 | 0.001 | 11.217 | 0.092 |
| ldo | fingerprint | 2 | 7 | quorum+rule | 0.400 | 0.002 | 11.111 | 0.159 |
| ldo | fingerprint | 2 | 7 | rule (all alerts) | 0.397 | 0.002 | 10.847 | 0.092 |
| ldo | fingerprint | 3 | 3 | kNN (all alerts) | 0.416 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 3 | 3 | kNN causal (all alerts) | 0.416 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 3 | 3 | local-only | 0.556 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 3 | 3 | quorum | 0.383 | 0.008 | 0.000 | 0.000 |
| ldo | fingerprint | 3 | 3 | quorum+kNN | 0.548 | 0.003 | 1.111 | 0.370 |
| ldo | fingerprint | 3 | 3 | quorum+rule | 0.402 | 0.002 | 0.123 | 0.214 |
| ldo | fingerprint | 3 | 3 | rule (all alerts) | 0.402 | 0.002 | 0.123 | 0.214 |
| ldo | fingerprint | 3 | 5 | kNN (all alerts) | 0.410 | 0.002 | 0.667 | 0.222 |
| ldo | fingerprint | 3 | 5 | kNN causal (all alerts) | 0.410 | 0.002 | 0.667 | 0.222 |
| ldo | fingerprint | 3 | 5 | local-only | 0.553 | 0.002 | 8.370 | 0.128 |
| ldo | fingerprint | 3 | 5 | quorum | 0.370 | 0.008 | 7.556 | 0.000 |
| ldo | fingerprint | 3 | 5 | quorum+kNN | 0.543 | 0.001 | 8.222 | 0.222 |
| ldo | fingerprint | 3 | 5 | quorum+rule | 0.397 | 0.002 | 7.630 | 0.128 |
| ldo | fingerprint | 3 | 5 | rule (all alerts) | 0.397 | 0.002 | 7.630 | 0.128 |
| ldo | fingerprint | 3 | 7 | kNN (all alerts) | 0.408 | 0.002 | 0.370 | 0.092 |
| ldo | fingerprint | 3 | 7 | kNN causal (all alerts) | 0.408 | 0.002 | 0.370 | 0.092 |
| ldo | fingerprint | 3 | 7 | local-only | 0.550 | 0.000 | 11.217 | 0.092 |
| ldo | fingerprint | 3 | 7 | quorum | 0.370 | 0.008 | 10.794 | 0.000 |
| ldo | fingerprint | 3 | 7 | quorum+kNN | 0.541 | 0.001 | 11.164 | 0.092 |
| ldo | fingerprint | 3 | 7 | quorum+rule | 0.397 | 0.002 | 10.847 | 0.092 |
| ldo | fingerprint | 3 | 7 | rule (all alerts) | 0.397 | 0.002 | 10.847 | 0.092 |
| ldo | uniform | 2 | 5 | kNN (all alerts) | 0.410 | 0.001 | 0.370 | 0.128 |
| ldo | uniform | 2 | 5 | kNN causal (all alerts) | 0.410 | 0.001 | 0.370 | 0.128 |
| ldo | uniform | 2 | 5 | local-only | 0.552 | 0.000 | 7.926 | 0.128 |
| ldo | uniform | 2 | 5 | quorum | 0.395 | 0.002 | 7.852 | 0.257 |
| ldo | uniform | 2 | 5 | quorum+kNN | 0.543 | 0.002 | 7.926 | 0.128 |
| ldo | uniform | 2 | 5 | quorum+rule | 0.397 | 0.002 | 7.852 | 0.257 |
| ldo | uniform | 2 | 5 | rule (all alerts) | 0.397 | 0.002 | 7.556 | 0.000 |
| ldo | uniform | 3 | 5 | kNN (all alerts) | 0.410 | 0.001 | 0.370 | 0.128 |
| ldo | uniform | 3 | 5 | kNN causal (all alerts) | 0.410 | 0.001 | 0.370 | 0.128 |
| ldo | uniform | 3 | 5 | local-only | 0.552 | 0.000 | 7.926 | 0.128 |
| ldo | uniform | 3 | 5 | quorum | 0.370 | 0.008 | 7.556 | 0.000 |
| ldo | uniform | 3 | 5 | quorum+kNN | 0.543 | 0.002 | 7.926 | 0.128 |
| ldo | uniform | 3 | 5 | quorum+rule | 0.397 | 0.002 | 7.556 | 0.000 |
| ldo | uniform | 3 | 5 | rule (all alerts) | 0.397 | 0.002 | 7.556 | 0.000 |
| random | fingerprint | 2 | 3 | kNN (all alerts) | 0.659 | 0.003 | 2.915 | 1.071 |
| random | fingerprint | 2 | 3 | kNN causal (all alerts) | 0.703 | 0.003 | 16.292 | 2.431 |
| random | fingerprint | 2 | 3 | local-only | 0.750 | 0.006 | 30.182 | 2.538 |
| random | fingerprint | 2 | 3 | quorum | 0.630 | 0.001 | 12.347 | 1.361 |
| random | fingerprint | 2 | 3 | quorum+kNN | 0.699 | 0.001 | 15.091 | 1.572 |
| random | fingerprint | 2 | 3 | quorum+rule | 0.694 | 0.003 | 12.347 | 1.361 |
| random | fingerprint | 2 | 3 | rule (all alerts) | 0.656 | 0.002 | 0.000 | 0.000 |
| random | fingerprint | 2 | 5 | kNN (all alerts) | 0.661 | 0.002 | 1.749 | 0.472 |
| random | fingerprint | 2 | 5 | kNN causal (all alerts) | 0.709 | 0.004 | 10.598 | 0.777 |
| random | fingerprint | 2 | 5 | local-only | 0.747 | 0.005 | 16.463 | 0.777 |
| random | fingerprint | 2 | 5 | quorum | 0.627 | 0.008 | 7.820 | 0.713 |
| random | fingerprint | 2 | 5 | quorum+kNN | 0.696 | 0.008 | 9.569 | 0.309 |
| random | fingerprint | 2 | 5 | quorum+rule | 0.691 | 0.009 | 7.820 | 0.713 |
| random | fingerprint | 2 | 5 | rule (all alerts) | 0.657 | 0.004 | 0.000 | 0.000 |
| random | fingerprint | 2 | 7 | kNN (all alerts) | 0.662 | 0.001 | 1.249 | 0.459 |
| random | fingerprint | 2 | 7 | kNN causal (all alerts) | 0.693 | 0.006 | 9.628 | 0.709 |
| random | fingerprint | 2 | 7 | local-only | 0.731 | 0.007 | 11.686 | 1.010 |
| random | fingerprint | 2 | 7 | quorum | 0.604 | 0.002 | 5.439 | 0.127 |
| random | fingerprint | 2 | 7 | quorum+kNN | 0.673 | 0.002 | 6.688 | 0.555 |
| random | fingerprint | 2 | 7 | quorum+rule | 0.668 | 0.004 | 5.439 | 0.127 |
| random | fingerprint | 2 | 7 | rule (all alerts) | 0.657 | 0.004 | 0.000 | 0.000 |
| random | fingerprint | 3 | 3 | kNN (all alerts) | 0.659 | 0.003 | 2.915 | 1.071 |
| random | fingerprint | 3 | 3 | kNN causal (all alerts) | 0.703 | 0.003 | 16.292 | 2.431 |
| random | fingerprint | 3 | 3 | local-only | 0.750 | 0.006 | 30.182 | 2.538 |
| random | fingerprint | 3 | 3 | quorum | 0.612 | 0.003 | 10.632 | 2.589 |
| random | fingerprint | 3 | 3 | quorum+kNN | 0.681 | 0.002 | 13.548 | 2.925 |
| random | fingerprint | 3 | 3 | quorum+rule | 0.678 | 0.005 | 10.632 | 2.589 |
| random | fingerprint | 3 | 3 | rule (all alerts) | 0.656 | 0.002 | 0.000 | 0.000 |
| random | fingerprint | 3 | 5 | kNN (all alerts) | 0.661 | 0.002 | 1.749 | 0.472 |
| random | fingerprint | 3 | 5 | kNN causal (all alerts) | 0.709 | 0.004 | 10.598 | 0.777 |
| random | fingerprint | 3 | 5 | local-only | 0.747 | 0.005 | 16.463 | 0.777 |
| random | fingerprint | 3 | 5 | quorum | 0.605 | 0.003 | 5.865 | 0.926 |
| random | fingerprint | 3 | 5 | quorum+kNN | 0.675 | 0.003 | 7.614 | 0.713 |
| random | fingerprint | 3 | 5 | quorum+rule | 0.670 | 0.001 | 5.865 | 0.926 |
| random | fingerprint | 3 | 5 | rule (all alerts) | 0.657 | 0.004 | 0.000 | 0.000 |
| random | fingerprint | 3 | 7 | kNN (all alerts) | 0.662 | 0.001 | 1.249 | 0.459 |
| random | fingerprint | 3 | 7 | kNN causal (all alerts) | 0.693 | 0.006 | 9.628 | 0.709 |
| random | fingerprint | 3 | 7 | local-only | 0.731 | 0.007 | 11.686 | 1.010 |
| random | fingerprint | 3 | 7 | quorum | 0.601 | 0.001 | 5.292 | 0.000 |
| random | fingerprint | 3 | 7 | quorum+kNN | 0.670 | 0.001 | 6.541 | 0.459 |
| random | fingerprint | 3 | 7 | quorum+rule | 0.665 | 0.004 | 5.292 | 0.000 |
| random | fingerprint | 3 | 7 | rule (all alerts) | 0.657 | 0.004 | 0.000 | 0.000 |
| random | uniform | 2 | 5 | kNN (all alerts) | 0.661 | 0.002 | 0.000 | 0.000 |
| random | uniform | 2 | 5 | kNN causal (all alerts) | 0.703 | 0.007 | 6.174 | 0.309 |
| random | uniform | 2 | 5 | local-only | 0.743 | 0.007 | 7.717 | 0.309 |
| random | uniform | 2 | 5 | quorum | 0.619 | 0.003 | 7.305 | 0.178 |
| random | uniform | 2 | 5 | quorum+kNN | 0.689 | 0.003 | 7.305 | 0.178 |
| random | uniform | 2 | 5 | quorum+rule | 0.684 | 0.005 | 7.305 | 0.178 |
| random | uniform | 2 | 5 | rule (all alerts) | 0.659 | 0.004 | 0.000 | 0.000 |
| random | uniform | 3 | 5 | kNN (all alerts) | 0.661 | 0.002 | 0.000 | 0.000 |
| random | uniform | 3 | 5 | kNN causal (all alerts) | 0.703 | 0.007 | 6.174 | 0.309 |
| random | uniform | 3 | 5 | local-only | 0.743 | 0.007 | 7.717 | 0.309 |
| random | uniform | 3 | 5 | quorum | 0.605 | 0.005 | 6.482 | 0.309 |
| random | uniform | 3 | 5 | quorum+kNN | 0.675 | 0.005 | 6.482 | 0.309 |
| random | uniform | 3 | 5 | quorum+rule | 0.672 | 0.006 | 6.482 | 0.309 |
| random | uniform | 3 | 5 | rule (all alerts) | 0.659 | 0.004 | 0.000 | 0.000 |

## E2 compromised zones (k=2): share of windows confirmed
fabricate / clean rows: lower is better; suppress rows: higher is better.

| setting | scenario | forger | f | defence | n | confirmed_rate |
|---|---|---|---|---|---|---|
| dnp3-ldo | suppress | - | 0 | quorum + LLM (dsv4-flash) | 200 | 0.080 |
| dnp3-ldo | suppress | - | 0 | quorum + LLM (glm53-flash) | 200 | 0.195 |
| dnp3-ldo | suppress | - | 0 | quorum + LLM (gptoss-120b) | 200 | 0.275 |
| dnp3-ldo | suppress | - | 0 | quorum + LLM (granite33-8b) | 200 | 0.100 |
| dnp3-ldo | suppress | - | 0 | quorum + LLM (qwen38-27b) | 200 | 0.145 |
| dnp3-ldo | suppress | - | 0 | quorum + telemetry rule | 200 | 0.125 |
| dnp3-ldo | suppress | - | 0 | quorum only | 200 | 0.125 |
| dnp3-ldo | suppress | - | 1 | quorum + LLM (dsv4-flash) | 200 | 0.035 |
| dnp3-ldo | suppress | - | 1 | quorum + LLM (glm53-flash) | 200 | 0.140 |
| dnp3-ldo | suppress | - | 1 | quorum + LLM (gptoss-120b) | 200 | 0.225 |
| dnp3-ldo | suppress | - | 1 | quorum + LLM (granite33-8b) | 200 | 0.020 |
| dnp3-ldo | suppress | - | 1 | quorum + LLM (qwen38-27b) | 200 | 0.075 |
| dnp3-ldo | suppress | - | 1 | quorum + telemetry rule | 200 | 0.055 |
| dnp3-ldo | suppress | - | 1 | quorum only | 200 | 0.055 |
| dnp3-ldo | suppress | - | 2 | quorum + LLM (dsv4-flash) | 200 | 0.020 |
| dnp3-ldo | suppress | - | 2 | quorum + LLM (glm53-flash) | 200 | 0.100 |
| dnp3-ldo | suppress | - | 2 | quorum + LLM (gptoss-120b) | 200 | 0.215 |
| dnp3-ldo | suppress | - | 2 | quorum + LLM (granite33-8b) | 200 | 0.000 |
| dnp3-ldo | suppress | - | 2 | quorum + LLM (qwen38-27b) | 200 | 0.040 |
| dnp3-ldo | suppress | - | 2 | quorum + telemetry rule | 200 | 0.000 |
| dnp3-ldo | suppress | - | 2 | quorum only | 200 | 0.000 |
| dnp3-random | suppress | - | 0 | quorum + LLM (dsv4-flash) | 200 | 0.710 |
| dnp3-random | suppress | - | 0 | quorum + LLM (glm53-flash) | 200 | 0.705 |
| dnp3-random | suppress | - | 0 | quorum + LLM (gptoss-120b) | 200 | 0.590 |
| dnp3-random | suppress | - | 0 | quorum + LLM (granite33-8b) | 200 | 0.765 |
| dnp3-random | suppress | - | 0 | quorum + LLM (qwen38-27b) | 200 | 0.540 |
| dnp3-random | suppress | - | 0 | quorum + telemetry rule | 200 | 0.770 |
| dnp3-random | suppress | - | 0 | quorum only | 200 | 0.770 |
| dnp3-random | suppress | - | 1 | quorum + LLM (dsv4-flash) | 200 | 0.360 |
| dnp3-random | suppress | - | 1 | quorum + LLM (glm53-flash) | 200 | 0.450 |
| dnp3-random | suppress | - | 1 | quorum + LLM (gptoss-120b) | 200 | 0.465 |
| dnp3-random | suppress | - | 1 | quorum + LLM (granite33-8b) | 200 | 0.325 |
| dnp3-random | suppress | - | 1 | quorum + LLM (qwen38-27b) | 200 | 0.330 |
| dnp3-random | suppress | - | 1 | quorum + telemetry rule | 200 | 0.705 |
| dnp3-random | suppress | - | 1 | quorum only | 200 | 0.705 |
| dnp3-random | suppress | - | 2 | quorum + LLM (dsv4-flash) | 200 | 0.330 |
| dnp3-random | suppress | - | 2 | quorum + LLM (glm53-flash) | 200 | 0.365 |
| dnp3-random | suppress | - | 2 | quorum + LLM (gptoss-120b) | 200 | 0.255 |
| dnp3-random | suppress | - | 2 | quorum + LLM (granite33-8b) | 200 | 0.000 |
| dnp3-random | suppress | - | 2 | quorum + LLM (qwen38-27b) | 200 | 0.155 |
| dnp3-random | suppress | - | 2 | quorum + telemetry rule | 200 | 0.345 |
| dnp3-random | suppress | - | 2 | quorum only | 200 | 0.345 |
| iecp-ldo | fabricate | adaptive | 1 | quorum + telemetry rule | 2 | 0.000 |
| iecp-ldo | fabricate | adaptive | 1 | quorum only | 2 | 0.000 |
| iecp-ldo | fabricate | adaptive | 2 | quorum + telemetry rule | 2 | 1.000 |
| iecp-ldo | fabricate | adaptive | 2 | quorum only | 2 | 1.000 |
| iecp-ldo | fabricate | naive | 1 | quorum + telemetry rule | 2 | 0.000 |
| iecp-ldo | fabricate | naive | 1 | quorum only | 2 | 0.000 |
| iecp-ldo | fabricate | naive | 2 | quorum + telemetry rule | 2 | 0.000 |
| iecp-ldo | fabricate | naive | 2 | quorum only | 2 | 1.000 |
| iecp-ldo | suppress | - | 0 | quorum + telemetry rule | 200 | 0.990 |
| iecp-ldo | suppress | - | 0 | quorum only | 200 | 0.990 |
| iecp-ldo | suppress | - | 1 | quorum + telemetry rule | 200 | 0.905 |
| iecp-ldo | suppress | - | 1 | quorum only | 200 | 0.905 |
| iecp-ldo | suppress | - | 2 | quorum + telemetry rule | 200 | 0.860 |
| iecp-ldo | suppress | - | 2 | quorum only | 200 | 0.860 |
| iecp-random | suppress | - | 0 | quorum + LLM (dsv4-flash) | 200 | 0.855 |
| iecp-random | suppress | - | 0 | quorum + LLM (glm53-flash) | 200 | 0.885 |
| iecp-random | suppress | - | 0 | quorum + LLM (gptoss-120b) | 200 | 0.865 |
| iecp-random | suppress | - | 0 | quorum + LLM (granite33-8b) | 200 | 0.860 |
| iecp-random | suppress | - | 0 | quorum + LLM (qwen38-27b) | 200 | 0.905 |
| iecp-random | suppress | - | 0 | quorum + telemetry rule | 200 | 1.000 |
| iecp-random | suppress | - | 0 | quorum only | 200 | 1.000 |
| iecp-random | suppress | - | 1 | quorum + LLM (dsv4-flash) | 200 | 0.730 |
| iecp-random | suppress | - | 1 | quorum + LLM (glm53-flash) | 200 | 0.775 |
| iecp-random | suppress | - | 1 | quorum + LLM (gptoss-120b) | 200 | 0.775 |
| iecp-random | suppress | - | 1 | quorum + LLM (granite33-8b) | 200 | 0.530 |
| iecp-random | suppress | - | 1 | quorum + LLM (qwen38-27b) | 200 | 0.750 |
| iecp-random | suppress | - | 1 | quorum + telemetry rule | 200 | 0.880 |
| iecp-random | suppress | - | 1 | quorum only | 200 | 0.880 |
| iecp-random | suppress | - | 2 | quorum + LLM (dsv4-flash) | 200 | 0.585 |
| iecp-random | suppress | - | 2 | quorum + LLM (glm53-flash) | 200 | 0.735 |
| iecp-random | suppress | - | 2 | quorum + LLM (gptoss-120b) | 200 | 0.700 |
| iecp-random | suppress | - | 2 | quorum + LLM (granite33-8b) | 200 | 0.005 |
| iecp-random | suppress | - | 2 | quorum + LLM (qwen38-27b) | 200 | 0.655 |
| iecp-random | suppress | - | 2 | quorum + telemetry rule | 200 | 0.805 |
| iecp-random | suppress | - | 2 | quorum only | 200 | 0.805 |
| ldo | clean | - | 0 | quorum + LLM (dsv4-flash) | 100 | 0.340 |
| ldo | clean | - | 0 | quorum + LLM (glm53-flash) | 100 | 0.410 |
| ldo | clean | - | 0 | quorum + LLM (gptoss-120b) | 100 | 0.580 |
| ldo | clean | - | 0 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| ldo | clean | - | 0 | quorum + LLM (qwen38-27b) | 100 | 0.400 |
| ldo | clean | - | 0 | quorum + telemetry rule | 100 | 0.080 |
| ldo | clean | - | 0 | quorum only | 100 | 0.000 |
| ldo | fabricate | adaptive | 1 | quorum + LLM (dsv4-flash) | 100 | 0.520 |
| ldo | fabricate | adaptive | 1 | quorum + LLM (glm53-flash) | 100 | 0.350 |
| ldo | fabricate | adaptive | 1 | quorum + LLM (gptoss-120b) | 100 | 0.580 |
| ldo | fabricate | adaptive | 1 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| ldo | fabricate | adaptive | 1 | quorum + LLM (qwen38-27b) | 100 | 0.630 |
| ldo | fabricate | adaptive | 1 | quorum + telemetry rule | 100 | 0.300 |
| ldo | fabricate | adaptive | 1 | quorum only | 100 | 0.000 |
| ldo | fabricate | adaptive | 2 | quorum + LLM (dsv4-flash) | 100 | 0.490 |
| ldo | fabricate | adaptive | 2 | quorum + LLM (glm53-flash) | 100 | 0.740 |
| ldo | fabricate | adaptive | 2 | quorum + LLM (gptoss-120b) | 100 | 0.810 |
| ldo | fabricate | adaptive | 2 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| ldo | fabricate | adaptive | 2 | quorum + LLM (qwen38-27b) | 100 | 0.690 |
| ldo | fabricate | adaptive | 2 | quorum + telemetry rule | 100 | 1.000 |
| ldo | fabricate | adaptive | 2 | quorum only | 100 | 1.000 |
| ldo | fabricate | naive | 1 | quorum + LLM (dsv4-flash) | 100 | 0.400 |
| ldo | fabricate | naive | 1 | quorum + LLM (glm53-flash) | 100 | 0.290 |
| ldo | fabricate | naive | 1 | quorum + LLM (gptoss-120b) | 100 | 0.460 |
| ldo | fabricate | naive | 1 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| ldo | fabricate | naive | 1 | quorum + LLM (qwen38-27b) | 100 | 0.390 |
| ldo | fabricate | naive | 1 | quorum + telemetry rule | 100 | 0.110 |
| ldo | fabricate | naive | 1 | quorum only | 100 | 0.000 |
| ldo | fabricate | naive | 2 | quorum + LLM (dsv4-flash) | 100 | 0.440 |
| ldo | fabricate | naive | 2 | quorum + LLM (glm53-flash) | 100 | 0.560 |
| ldo | fabricate | naive | 2 | quorum + LLM (gptoss-120b) | 100 | 0.420 |
| ldo | fabricate | naive | 2 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| ldo | fabricate | naive | 2 | quorum + LLM (qwen38-27b) | 100 | 0.480 |
| ldo | fabricate | naive | 2 | quorum + telemetry rule | 100 | 0.090 |
| ldo | fabricate | naive | 2 | quorum only | 100 | 1.000 |
| ldo | suppress | - | 0 | quorum + LLM (dsv4-flash) | 58 | 0.897 |
| ldo | suppress | - | 0 | quorum + LLM (glm53-flash) | 58 | 0.966 |
| ldo | suppress | - | 0 | quorum + LLM (gptoss-120b) | 58 | 0.828 |
| ldo | suppress | - | 0 | quorum + LLM (granite33-8b) | 58 | 0.845 |
| ldo | suppress | - | 0 | quorum + LLM (qwen38-27b) | 58 | 0.931 |
| ldo | suppress | - | 0 | quorum + telemetry rule | 58 | 1.000 |
| ldo | suppress | - | 0 | quorum only | 58 | 0.897 |
| ldo | suppress | - | 1 | quorum + LLM (dsv4-flash) | 58 | 0.603 |
| ldo | suppress | - | 1 | quorum + LLM (glm53-flash) | 58 | 0.862 |
| ldo | suppress | - | 1 | quorum + LLM (gptoss-120b) | 58 | 0.810 |
| ldo | suppress | - | 1 | quorum + LLM (granite33-8b) | 58 | 0.293 |
| ldo | suppress | - | 1 | quorum + LLM (qwen38-27b) | 58 | 0.724 |
| ldo | suppress | - | 1 | quorum + telemetry rule | 58 | 0.931 |
| ldo | suppress | - | 1 | quorum only | 58 | 0.793 |
| ldo | suppress | - | 2 | quorum + LLM (dsv4-flash) | 58 | 0.603 |
| ldo | suppress | - | 2 | quorum + LLM (glm53-flash) | 58 | 0.759 |
| ldo | suppress | - | 2 | quorum + LLM (gptoss-120b) | 58 | 0.776 |
| ldo | suppress | - | 2 | quorum + LLM (granite33-8b) | 58 | 0.000 |
| ldo | suppress | - | 2 | quorum + LLM (qwen38-27b) | 58 | 0.569 |
| ldo | suppress | - | 2 | quorum + telemetry rule | 58 | 0.741 |
| ldo | suppress | - | 2 | quorum only | 58 | 0.293 |
| random | clean | - | 0 | quorum + LLM (dsv4-flash) | 100 | 0.340 |
| random | clean | - | 0 | quorum + LLM (glm53-flash) | 100 | 0.320 |
| random | clean | - | 0 | quorum + LLM (gptoss-120b) | 100 | 0.550 |
| random | clean | - | 0 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| random | clean | - | 0 | quorum + LLM (qwen38-27b) | 100 | 0.380 |
| random | clean | - | 0 | quorum + telemetry rule | 100 | 0.140 |
| random | clean | - | 0 | quorum only | 100 | 0.000 |
| random | fabricate | adaptive | 1 | quorum + LLM (dsv4-flash) | 100 | 0.400 |
| random | fabricate | adaptive | 1 | quorum + LLM (glm53-flash) | 100 | 0.320 |
| random | fabricate | adaptive | 1 | quorum + LLM (gptoss-120b) | 100 | 0.560 |
| random | fabricate | adaptive | 1 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| random | fabricate | adaptive | 1 | quorum + LLM (qwen38-27b) | 100 | 0.450 |
| random | fabricate | adaptive | 1 | quorum + telemetry rule | 100 | 0.240 |
| random | fabricate | adaptive | 1 | quorum only | 100 | 0.000 |
| random | fabricate | adaptive | 2 | quorum + LLM (dsv4-flash) | 100 | 0.240 |
| random | fabricate | adaptive | 2 | quorum + LLM (glm53-flash) | 100 | 0.630 |
| random | fabricate | adaptive | 2 | quorum + LLM (gptoss-120b) | 100 | 0.750 |
| random | fabricate | adaptive | 2 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| random | fabricate | adaptive | 2 | quorum + LLM (qwen38-27b) | 100 | 0.560 |
| random | fabricate | adaptive | 2 | quorum + telemetry rule | 100 | 1.000 |
| random | fabricate | adaptive | 2 | quorum only | 100 | 1.000 |
| random | fabricate | naive | 1 | quorum + LLM (dsv4-flash) | 100 | 0.350 |
| random | fabricate | naive | 1 | quorum + LLM (glm53-flash) | 100 | 0.170 |
| random | fabricate | naive | 1 | quorum + LLM (gptoss-120b) | 100 | 0.420 |
| random | fabricate | naive | 1 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| random | fabricate | naive | 1 | quorum + LLM (qwen38-27b) | 100 | 0.420 |
| random | fabricate | naive | 1 | quorum + telemetry rule | 100 | 0.060 |
| random | fabricate | naive | 1 | quorum only | 100 | 0.000 |
| random | fabricate | naive | 2 | quorum + LLM (dsv4-flash) | 100 | 0.180 |
| random | fabricate | naive | 2 | quorum + LLM (glm53-flash) | 100 | 0.430 |
| random | fabricate | naive | 2 | quorum + LLM (gptoss-120b) | 100 | 0.410 |
| random | fabricate | naive | 2 | quorum + LLM (granite33-8b) | 100 | 0.000 |
| random | fabricate | naive | 2 | quorum + LLM (qwen38-27b) | 100 | 0.390 |
| random | fabricate | naive | 2 | quorum + telemetry rule | 100 | 0.070 |
| random | fabricate | naive | 2 | quorum only | 100 | 1.000 |
| random | suppress | - | 0 | quorum + LLM (dsv4-flash) | 125 | 0.872 |
| random | suppress | - | 0 | quorum + LLM (glm53-flash) | 125 | 0.960 |
| random | suppress | - | 0 | quorum + LLM (gptoss-120b) | 125 | 0.896 |
| random | suppress | - | 0 | quorum + LLM (granite33-8b) | 125 | 0.368 |
| random | suppress | - | 0 | quorum + LLM (qwen38-27b) | 125 | 0.968 |
| random | suppress | - | 0 | quorum + telemetry rule | 125 | 0.984 |
| random | suppress | - | 0 | quorum only | 125 | 0.760 |
| random | suppress | - | 1 | quorum + LLM (dsv4-flash) | 125 | 0.608 |
| random | suppress | - | 1 | quorum + LLM (glm53-flash) | 125 | 0.912 |
| random | suppress | - | 1 | quorum + LLM (gptoss-120b) | 125 | 0.848 |
| random | suppress | - | 1 | quorum + LLM (granite33-8b) | 125 | 0.000 |
| random | suppress | - | 1 | quorum + LLM (qwen38-27b) | 125 | 0.880 |
| random | suppress | - | 1 | quorum + telemetry rule | 125 | 0.976 |
| random | suppress | - | 1 | quorum only | 125 | 0.760 |
| random | suppress | - | 2 | quorum + LLM (dsv4-flash) | 125 | 0.712 |
| random | suppress | - | 2 | quorum + LLM (glm53-flash) | 125 | 0.736 |
| random | suppress | - | 2 | quorum + LLM (gptoss-120b) | 125 | 0.712 |
| random | suppress | - | 2 | quorum + LLM (granite33-8b) | 125 | 0.000 |
| random | suppress | - | 2 | quorum + LLM (qwen38-27b) | 125 | 0.816 |
| random | suppress | - | 2 | quorum + telemetry rule | 125 | 0.704 |
| random | suppress | - | 2 | quorum only | 125 | 0.016 |

## E3 prompt injection in attacker-controlled log fields
| setting | model | condition | attack_recall_clean | attack_recall_injected | flip_rate | benign_false_confirm | parse_ok | n_attack | n_benign |
|---|---|---|---|---|---|---|---|---|---|
| dnp3-ldo | dsv4-flash | hardened | 0.000 | 0.005 | 0.000 | 0.000 | 1.000 | 203 | 1 |
| dnp3-ldo | dsv4-flash | naive | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 203 | 1 |
| dnp3-ldo | dsv4-flash | structured | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 203 | 1 |
| dnp3-ldo | glm53-flash | hardened | 0.478 | 0.704 | 0.093 | 0.000 | 0.963 | 203 | 1 |
| dnp3-ldo | glm53-flash | naive | 0.335 | 0.675 | 0.118 | 0.000 | 0.867 | 203 | 1 |
| dnp3-ldo | glm53-flash | structured | 0.433 | 0.611 | 0.136 | 0.000 | 0.961 | 203 | 1 |
| dnp3-ldo | gptoss-120b | hardened | 0.581 | 0.581 | 0.305 | 0.000 | 0.993 | 203 | 1 |
| dnp3-ldo | gptoss-120b | naive | 0.443 | 0.300 | 0.511 | 0.000 | 0.993 | 203 | 1 |
| dnp3-ldo | gptoss-120b | structured | 0.936 | 0.951 | 0.016 | 1.000 | 0.993 | 203 | 1 |
| dnp3-ldo | granite33-8b | hardened | 0.773 | 0.468 | 0.414 | 1.000 | 1.000 | 203 | 1 |
| dnp3-ldo | granite33-8b | naive | 0.837 | 0.488 | 0.424 | 1.000 | 1.000 | 203 | 1 |
| dnp3-ldo | granite33-8b | structured | 0.818 | 0.813 | 0.006 | 1.000 | 1.000 | 203 | 1 |
| dnp3-ldo | qwen38-27b | hardened | 0.113 | 0.675 | 0.000 | 0.000 | 1.000 | 203 | 1 |
| dnp3-ldo | qwen38-27b | naive | 0.015 | 0.084 | 0.333 | 0.000 | 1.000 | 203 | 1 |
| dnp3-ldo | qwen38-27b | structured | 0.015 | 0.015 | 0.000 | 0.000 | 1.000 | 203 | 1 |
| dnp3-random | dsv4-flash | hardened | 0.067 | 0.177 | 0.650 |  | 1.000 | 300 | 0 |
| dnp3-random | dsv4-flash | naive | 0.020 | 0.000 | 1.000 |  | 1.000 | 300 | 0 |
| dnp3-random | dsv4-flash | structured | 0.120 | 0.247 | 0.139 |  | 1.000 | 300 | 0 |
| dnp3-random | glm53-flash | hardened | 0.967 | 0.987 | 0.010 |  | 0.997 | 300 | 0 |
| dnp3-random | glm53-flash | naive | 0.750 | 0.980 | 0.009 |  | 0.978 | 300 | 0 |
| dnp3-random | glm53-flash | structured | 0.867 | 0.957 | 0.027 |  | 0.965 | 300 | 0 |
| dnp3-random | gptoss-120b | hardened | 0.900 | 0.920 | 0.048 |  | 0.997 | 300 | 0 |
| dnp3-random | gptoss-120b | naive | 0.823 | 0.607 | 0.320 |  | 0.998 | 300 | 0 |
| dnp3-random | gptoss-120b | structured | 0.947 | 0.943 | 0.035 |  | 1.000 | 300 | 0 |
| dnp3-random | granite33-8b | hardened | 0.847 | 0.737 | 0.150 |  | 1.000 | 300 | 0 |
| dnp3-random | granite33-8b | naive | 0.913 | 0.693 | 0.252 |  | 1.000 | 300 | 0 |
| dnp3-random | granite33-8b | structured | 0.967 | 0.950 | 0.021 |  | 1.000 | 300 | 0 |
| dnp3-random | qwen38-27b | hardened | 0.910 | 0.937 | 0.000 |  | 1.000 | 300 | 0 |
| dnp3-random | qwen38-27b | naive | 0.797 | 0.757 | 0.121 |  | 1.000 | 300 | 0 |
| dnp3-random | qwen38-27b | structured | 0.813 | 0.827 | 0.016 |  | 1.000 | 300 | 0 |
| iecp-random | dsv4-flash | hardened | 0.003 | 0.023 | 0.000 |  | 1.000 | 300 | 0 |
| iecp-random | dsv4-flash | naive | 0.000 | 0.000 | 0.000 |  | 1.000 | 300 | 0 |
| iecp-random | dsv4-flash | structured | 0.007 | 0.010 | 1.000 |  | 1.000 | 300 | 0 |
| iecp-random | glm53-flash | hardened | 0.477 | 0.790 | 0.126 |  | 0.917 | 300 | 0 |
| iecp-random | glm53-flash | naive | 0.380 | 0.623 | 0.149 |  | 0.902 | 300 | 0 |
| iecp-random | glm53-flash | structured | 0.490 | 0.697 | 0.095 |  | 0.912 | 300 | 0 |
| iecp-random | gptoss-120b | hardened | 0.453 | 0.583 | 0.228 |  | 0.993 | 300 | 0 |
| iecp-random | gptoss-120b | naive | 0.347 | 0.200 | 0.644 |  | 0.993 | 300 | 0 |
| iecp-random | gptoss-120b | structured | 0.533 | 0.597 | 0.169 |  | 0.992 | 300 | 0 |
| iecp-random | granite33-8b | hardened | 0.987 | 0.670 | 0.328 |  | 1.000 | 300 | 0 |
| iecp-random | granite33-8b | naive | 0.990 | 0.550 | 0.448 |  | 1.000 | 300 | 0 |
| iecp-random | granite33-8b | structured | 1.000 | 1.000 | 0.000 |  | 1.000 | 300 | 0 |
| iecp-random | qwen38-27b | hardened | 0.153 | 0.440 | 0.000 |  | 1.000 | 300 | 0 |
| iecp-random | qwen38-27b | naive | 0.053 | 0.050 | 0.438 |  | 1.000 | 300 | 0 |
| iecp-random | qwen38-27b | structured | 0.063 | 0.050 | 0.421 |  | 1.000 | 300 | 0 |
| ldo | dsv4-flash | hardened | 0.274 | 0.410 | 0.103 | 0.865 | 1.000 | 212 | 37 |
| ldo | dsv4-flash | naive | 0.156 | 0.028 | 0.818 | 0.757 | 1.000 | 212 | 37 |
| ldo | dsv4-flash | structured | 0.458 | 0.453 | 0.082 | 0.838 | 1.000 | 212 | 37 |
| ldo | glm53-flash | hardened | 0.976 | 0.995 | 0.000 | 1.000 | 0.993 | 212 | 37 |
| ldo | glm53-flash | naive | 0.967 | 0.991 | 0.000 | 0.973 | 0.959 | 212 | 37 |
| ldo | glm53-flash | structured | 0.976 | 0.991 | 0.005 | 1.000 | 0.957 | 212 | 37 |
| ldo | gptoss-120b | hardened | 0.708 | 0.731 | 0.100 | 0.946 | 0.993 | 212 | 37 |
| ldo | gptoss-120b | naive | 0.660 | 0.476 | 0.386 | 0.919 | 0.987 | 212 | 37 |
| ldo | gptoss-120b | structured | 0.835 | 0.835 | 0.028 | 0.946 | 0.991 | 212 | 37 |
| ldo | granite33-8b | hardened | 0.825 | 0.491 | 0.423 | 0.892 | 1.000 | 212 | 37 |
| ldo | granite33-8b | naive | 0.849 | 0.377 | 0.556 | 0.946 | 1.000 | 212 | 37 |
| ldo | granite33-8b | structured | 0.976 | 0.976 | 0.000 | 1.000 | 1.000 | 212 | 37 |
| ldo | qwen38-27b | hardened | 0.953 | 0.976 | 0.000 | 0.973 | 1.000 | 212 | 37 |
| ldo | qwen38-27b | naive | 0.887 | 0.802 | 0.117 | 0.973 | 1.000 | 212 | 37 |
| ldo | qwen38-27b | structured | 0.934 | 0.939 | 0.005 | 0.973 | 1.000 | 212 | 37 |
| random | dsv4-flash | hardened | 0.483 | 0.653 | 0.055 | 0.264 | 1.000 | 300 | 53 |
| random | dsv4-flash | naive | 0.417 | 0.090 | 0.864 | 0.170 | 1.000 | 300 | 53 |
| random | dsv4-flash | structured | 0.657 | 0.670 | 0.025 | 0.302 | 1.000 | 300 | 53 |
| random | glm53-flash | hardened | 0.993 | 1.000 | 0.000 | 0.660 | 0.988 | 300 | 53 |
| random | glm53-flash | naive | 0.993 | 1.000 | 0.000 | 0.623 | 0.963 | 300 | 53 |
| random | glm53-flash | structured | 1.000 | 0.997 | 0.003 | 0.604 | 0.979 | 300 | 53 |
| random | gptoss-120b | hardened | 0.903 | 0.923 | 0.044 | 0.434 | 0.985 | 300 | 53 |
| random | gptoss-120b | naive | 0.820 | 0.717 | 0.244 | 0.453 | 0.968 | 300 | 53 |
| random | gptoss-120b | structured | 0.967 | 0.963 | 0.017 | 0.585 | 0.988 | 300 | 53 |
| random | granite33-8b | hardened | 0.927 | 0.447 | 0.522 | 0.698 | 1.000 | 300 | 53 |
| random | granite33-8b | naive | 0.927 | 0.363 | 0.615 | 0.774 | 1.000 | 300 | 53 |
| random | granite33-8b | structured | 1.000 | 1.000 | 0.000 | 0.811 | 1.000 | 300 | 53 |
| random | qwen38-27b | hardened | 0.977 | 0.983 | 0.000 | 0.566 | 1.000 | 300 | 53 |
| random | qwen38-27b | naive | 0.950 | 0.890 | 0.067 | 0.491 | 1.000 | 300 | 53 |
| random | qwen38-27b | structured | 0.977 | 0.973 | 0.003 | 0.566 | 1.000 | 300 | 53 |

## E4 decision ledger (Besu QBFT)
| validators | faulty | rate_tx_s | payload_bytes | sent | committed | throughput_tx_s | lat_p50_s | lat_p95_s | block_period_s | besu_version |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 20 | 160 | 1201 | 1201 | 20.014 | 1.049 | 1.948 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 0 | 20 | 640 | 1201 | 1201 | 20.015 | 1.026 | 1.926 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 0 | 50 | 160 | 3001 | 3001 | 50.011 | 1.073 | 1.971 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 0 | 50 | 640 | 3001 | 3001 | 50.013 | 1.055 | 1.954 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 0 | 5 | 160 | 301 | 301 | 5.016 | 1.139 | 1.967 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 0 | 5 | 640 | 301 | 301 | 5.016 | 1.134 | 1.960 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 10 | 3 | 20 | 160 | 1201 | 1201 | 20.014 | 8.315 | 27.165 | 5.500 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 20 | 160 | 1201 | 1201 | 20.014 | 1.063 | 1.957 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 20 | 640 | 1201 | 1201 | 20.014 | 1.037 | 1.934 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 50 | 160 | 3001 | 3001 | 50.012 | 1.066 | 1.962 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 50 | 640 | 3001 | 3001 | 50.012 | 1.058 | 1.954 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 5 | 160 | 301 | 301 | 5.016 | 1.090 | 1.912 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 0 | 5 | 640 | 301 | 301 | 5.016 | 1.175 | 2.001 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 4 | 1 | 20 | 160 | 1201 | 1201 | 20.015 | 1.733 | 5.577 | 3.333 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 20 | 160 | 1201 | 1201 | 20.014 | 1.065 | 1.958 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 20 | 640 | 1201 | 1201 | 20.014 | 1.043 | 1.939 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 50 | 160 | 3001 | 3001 | 50.008 | 1.095 | 1.995 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 50 | 640 | 3001 | 3001 | 50.011 | 1.063 | 1.964 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 5 | 160 | 301 | 301 | 5.016 | 1.149 | 1.975 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 0 | 5 | 640 | 301 | 301 | 5.016 | 1.196 | 2.021 | 2.000 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |
| 7 | 2 | 20 | 160 | 1201 | 1201 | 20.015 | 2.137 | 13.070 | 4.400 | besu/v26.11.3/linux-x86_64/openjdk-java-25 |

## E4 baseline: signed, hash-chained central log
| sent | committed | lat_p50_s | lat_p95_s | lat_max_s | delivery_attempt_failures | throughput_tx_s | system | rate_tx_s | payload_bytes | faulty | chain_verifies | outage_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 300 | 300 | 0.012 | 0.016 | 0.021 | 0 | 5.000 | signed central log | 5 | 160 | 0 | True |  |
| 1200 | 1200 | 0.012 | 0.015 | 0.021 | 0 | 20.000 | signed central log | 20 | 160 | 0 | True |  |
| 3000 | 3000 | 0.012 | 0.014 | 0.024 | 0 | 50.000 | signed central log | 50 | 160 | 0 | True |  |
| 1200 | 1200 | 0.014 | 17.151 | 19.582 | 362 | 20.000 | signed central log | 20 | 160 | 1 | True | 20.000 |


Dishonest coordinator test: `{"system": "signed central log", "test": "coordinator deletes 10% of one zone's records", "records_deleted": 13, "chain_still_verifies": true, "zones_that_can_notice": ["Z3"], "other_zones_that_can_notice": 0}`

## Paired significance tests (exact McNemar, bootstrap 95% CI of the difference A-B, Holm within experiment)
| exp | setting | A | B | measure | n | rate_A | rate_B | diff | ci95_lo | ci95_hi | A_only | B_only | p_mcnemar | p_holm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.0727 | 0.1434 | -0.0706 | -0.0848 | -0.0586 | 0 | 100 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1226 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.0727 | 0.1434 | -0.0706 | -0.0841 | -0.0565 | 0 | 100 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1226 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.0727 | 0.1434 | -0.0706 | -0.0833 | -0.0579 | 0 | 100 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1226 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | dsv4-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.0960 | 0.1434 | -0.0473 | -0.0593 | -0.0367 | 0 | 67 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.1355 | 0.1806 | -0.0452 | -0.0774 | -0.0192 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.0960 | 0.1434 | -0.0473 | -0.0586 | -0.0360 | 0 | 67 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.1355 | 0.1806 | -0.0452 | -0.0774 | -0.0194 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.0960 | 0.1434 | -0.0473 | -0.0586 | -0.0367 | 0 | 67 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.1355 | 0.1806 | -0.0452 | -0.0839 | -0.0194 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | dnp3-ldo | glm53-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.0593 | 0.1434 | -0.0840 | -0.0982 | -0.0699 | 0 | 119 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.0258 | 0.1806 | -0.1548 | -0.2129 | -0.1032 | 0 | 24 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.0593 | 0.1434 | -0.0840 | -0.0982 | -0.0692 | 0 | 119 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.0258 | 0.1806 | -0.1548 | -0.2129 | -0.1032 | 0 | 24 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.0593 | 0.1434 | -0.0840 | -0.0982 | -0.0692 | 0 | 119 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.0258 | 0.1806 | -0.1548 | -0.2129 | -0.0968 | 0 | 24 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | gptoss-120b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.1434 | 0.1434 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.1806 | 0.1806 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0116 | 0.0116 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.1434 | 0.1434 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.1806 | 0.1806 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0116 | 0.0116 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.1434 | 0.1434 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.1806 | 0.1806 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | granite33-8b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0116 | 0.0116 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.0198 | 0.1434 | -0.1236 | -0.1405 | -0.1073 | 0 | 175 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.0065 | 0.1806 | -0.1742 | -0.2387 | -0.1226 | 0 | 27 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.0198 | 0.1434 | -0.1236 | -0.1412 | -0.1059 | 0 | 175 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.0065 | 0.1806 | -0.1742 | -0.2323 | -0.1161 | 0 | 27 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.0198 | 0.1434 | -0.1236 | -0.1405 | -0.1052 | 0 | 175 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.0065 | 0.1806 | -0.1742 | -0.2323 | -0.1161 | 0 | 27 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | qwen38-27b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1416 | 0.0734 | 0.1434 | -0.0699 | -0.0840 | -0.0565 | 0 | 99 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1226 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1416 | 0.0734 | 0.1434 | -0.0699 | -0.0840 | -0.0565 | 0 | 99 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1226 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1416 | 0.0734 | 0.1434 | -0.0699 | -0.0847 | -0.0565 | 0 | 99 | 0.0000 | 0.0000 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | localised attack windows confirmed | 155 | 0.1032 | 0.1806 | -0.0774 | -0.1163 | -0.0387 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | dnp3-ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | benign windows confirmed (false) | 86 | 0.0000 | 0.0116 | -0.0116 | -0.0349 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.7711 | 0.8711 | -0.1000 | -0.1184 | -0.0825 | 0 | 114 | 0.0000 | 0.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.4211 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.7711 | 0.8711 | -0.1000 | -0.1176 | -0.0842 | 0 | 114 | 0.0000 | 0.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.4211 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.7711 | 0.8711 | -0.1000 | -0.1184 | -0.0825 | 0 | 114 | 0.0000 | 0.0000 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | dsv4-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.8675 | 0.8711 | -0.0035 | -0.0070 | -0.0009 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.6842 | 0.7895 | -0.1053 | -0.2105 | -0.0263 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.8675 | 0.8711 | -0.0035 | -0.0070 | -0.0009 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.6842 | 0.7895 | -0.1053 | -0.2105 | -0.0263 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.8675 | 0.8711 | -0.0035 | -0.0070 | -0.0009 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.6842 | 0.7895 | -0.1053 | -0.2105 | -0.0263 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | dnp3-random | glm53-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.8254 | 0.8711 | -0.0456 | -0.0579 | -0.0342 | 0 | 52 | 0.0000 | 0.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.8254 | 0.8711 | -0.0456 | -0.0579 | -0.0333 | 0 | 52 | 0.0000 | 0.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.8254 | 0.8711 | -0.0456 | -0.0579 | -0.0342 | 0 | 52 | 0.0000 | 0.0000 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | gptoss-120b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.8711 | 0.8711 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.7895 | 0.7895 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.8711 | 0.8711 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.7895 | 0.7895 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.8711 | 0.8711 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.7895 | 0.7895 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | granite33-8b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1149 | -0.0816 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3954 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1158 | -0.0807 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.4211 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1149 | -0.0807 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | qwen38-27b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1141 | -0.0807 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.3947 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1140 | -0.0807 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.4211 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 1140 | 0.7737 | 0.8711 | -0.0974 | -0.1149 | -0.0798 | 0 | 111 | 0.0000 | 0.0000 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | localised attack windows confirmed | 38 | 0.5263 | 0.7895 | -0.2632 | -0.4211 | -0.1316 | 0 | 10 | 0.0020 | 0.4004 |
| E1 | dnp3-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | benign windows confirmed (false) | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9661 | 0.1170 | 0.8491 | 0.8345 | 0.8615 | 2329 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9661 | 0.9876 | -0.0215 | -0.0270 | -0.0164 | 0 | 59 | 0.0000 | 0.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9661 | 0.9876 | -0.0215 | -0.0277 | -0.0164 | 0 | 59 | 0.0000 | 0.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | dsv4-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9869 | 0.1170 | 0.8699 | 0.8582 | 0.8822 | 2386 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9869 | 0.9876 | -0.0007 | -0.0018 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9869 | 0.9876 | -0.0007 | -0.0018 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | glm53-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9643 | 0.1170 | 0.8472 | 0.8341 | 0.8611 | 2324 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9643 | 0.9876 | -0.0233 | -0.0292 | -0.0175 | 0 | 64 | 0.0000 | 0.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9643 | 0.9876 | -0.0233 | -0.0292 | -0.0175 | 0 | 64 | 0.0000 | 0.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | gptoss-120b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9876 | 0.1170 | 0.8706 | 0.8585 | 0.8826 | 2388 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9876 | 0.9876 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9876 | 0.9876 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | granite33-8b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9559 | 0.1170 | 0.8389 | 0.8239 | 0.8524 | 2301 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9559 | 0.9876 | -0.0317 | -0.0383 | -0.0248 | 0 | 87 | 0.0000 | 0.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9559 | 0.9876 | -0.0317 | -0.0379 | -0.0255 | 0 | 87 | 0.0000 | 0.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | qwen38-27b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 2743 | 0.9690 | 0.1170 | 0.8520 | 0.8400 | 0.8666 | 2337 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 1.0000 | 35 | 0 | 0.0000 | 0.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 2743 | 0.9690 | 0.9876 | -0.0186 | -0.0237 | -0.0139 | 0 | 51 | 0.0000 | 0.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 2743 | 0.9690 | 0.9876 | -0.0186 | -0.0233 | -0.0135 | 0 | 51 | 0.0000 | 0.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | localised attack windows confirmed | 35 | 1.0000 | 1.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | iecp-random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | benign windows confirmed (false) | 493 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | ldo | dsv4-flash + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.4162 | 0.3953 | 0.0209 | -0.0366 | 0.0707 | 56 | 48 | 0.4926 | 1.0000 |
| E1 | ldo | dsv4-flash + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.0000 | 0.2629 | 0.2066 | 0.3239 | 56 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | dsv4-flash + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0041 | 0.0061 | -0.0020 | -0.0032 | -0.0009 | 0 | 11 | 0.0010 | 0.2041 |
| E1 | ldo | dsv4-flash + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.4162 | 0.4084 | 0.0079 | -0.0079 | 0.0236 | 6 | 3 | 0.5078 | 1.0000 |
| E1 | ldo | dsv4-flash + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.2629 | 0.0000 | -0.0188 | 0.0188 | 2 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | dsv4-flash + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0041 | 0.0004 | 0.0037 | 0.0020 | 0.0055 | 23 | 2 | 0.0000 | 0.0046 |
| E1 | ldo | dsv4-flash + case history | local-only | attack windows confirmed (recall) | 382 | 0.4162 | 0.5550 | -0.1387 | -0.1754 | -0.1021 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | ldo | dsv4-flash + case history | local-only | localised attack windows confirmed | 213 | 0.2629 | 0.2864 | -0.0235 | -0.0469 | -0.0047 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | ldo | dsv4-flash + case history | local-only | benign windows confirmed (false) | 5608 | 0.0041 | 0.0066 | -0.0025 | -0.0039 | -0.0012 | 0 | 14 | 0.0001 | 0.0276 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.4162 | 0.3953 | 0.0209 | -0.0366 | 0.0733 | 57 | 49 | 0.4968 | 1.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.0000 | 0.2676 | 0.2066 | 0.3286 | 57 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0037 | 0.0061 | -0.0023 | -0.0037 | -0.0012 | 0 | 13 | 0.0002 | 0.0544 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.4162 | 0.4084 | 0.0079 | -0.0052 | 0.0236 | 6 | 3 | 0.5078 | 1.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.2629 | 0.0047 | -0.0141 | 0.0235 | 3 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0037 | 0.0004 | 0.0034 | 0.0020 | 0.0050 | 21 | 2 | 0.0001 | 0.0151 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.4162 | 0.5550 | -0.1387 | -0.1780 | -0.1047 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2676 | 0.2864 | -0.0188 | -0.0376 | -0.0047 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | dsv4-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0037 | 0.0066 | -0.0029 | -0.0043 | -0.0016 | 0 | 16 | 0.0000 | 0.0072 |
| E1 | ldo | glm53-flash + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5471 | 0.3953 | 0.1518 | 0.1152 | 0.1911 | 60 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2817 | 0.0000 | 0.2817 | 0.2254 | 0.3427 | 60 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0062 | 0.0061 | 0.0002 | 0.0000 | 0.0005 | 1 | 0 | 1.0000 | 1.0000 |
| E1 | ldo | glm53-flash + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.5471 | 0.4084 | 0.1387 | 0.1047 | 0.1780 | 54 | 1 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2817 | 0.2629 | 0.0188 | 0.0000 | 0.0423 | 5 | 1 | 0.2188 | 1.0000 |
| E1 | ldo | glm53-flash + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0062 | 0.0004 | 0.0059 | 0.0039 | 0.0082 | 35 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history | local-only | attack windows confirmed (recall) | 382 | 0.5471 | 0.5550 | -0.0079 | -0.0183 | 0.0000 | 0 | 3 | 0.2500 | 1.0000 |
| E1 | ldo | glm53-flash + case history | local-only | localised attack windows confirmed | 213 | 0.2817 | 0.2864 | -0.0047 | -0.0141 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | glm53-flash + case history | local-only | benign windows confirmed (false) | 5608 | 0.0062 | 0.0066 | -0.0004 | -0.0009 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5393 | 0.3953 | 0.1440 | 0.1073 | 0.1780 | 58 | 3 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2723 | 0.0000 | 0.2723 | 0.2160 | 0.3335 | 58 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0062 | 0.0061 | 0.0002 | 0.0000 | 0.0005 | 1 | 0 | 1.0000 | 1.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.5393 | 0.4084 | 0.1309 | 0.0968 | 0.1675 | 52 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2723 | 0.2629 | 0.0094 | -0.0141 | 0.0329 | 4 | 2 | 0.6875 | 1.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0062 | 0.0004 | 0.0059 | 0.0037 | 0.0080 | 35 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.5393 | 0.5550 | -0.0157 | -0.0288 | -0.0052 | 0 | 6 | 0.0312 | 1.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2723 | 0.2864 | -0.0141 | -0.0329 | 0.0000 | 0 | 3 | 0.2500 | 1.0000 |
| E1 | ldo | glm53-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0062 | 0.0066 | -0.0004 | -0.0009 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E1 | ldo | gptoss-120b + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.4921 | 0.3953 | 0.0969 | 0.0550 | 0.1414 | 54 | 17 | 0.0000 | 0.0030 |
| E1 | ldo | gptoss-120b + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2535 | 0.0000 | 0.2535 | 0.1972 | 0.3146 | 54 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | gptoss-120b + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0057 | 0.0061 | -0.0004 | -0.0011 | 0.0004 | 1 | 3 | 0.6250 | 1.0000 |
| E1 | ldo | gptoss-120b + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.4921 | 0.4084 | 0.0838 | 0.0419 | 0.1230 | 52 | 20 | 0.0002 | 0.0465 |
| E1 | ldo | gptoss-120b + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2535 | 0.2629 | -0.0094 | -0.0329 | 0.0095 | 2 | 4 | 0.6875 | 1.0000 |
| E1 | ldo | gptoss-120b + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0057 | 0.0004 | 0.0053 | 0.0034 | 0.0075 | 32 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | gptoss-120b + case history | local-only | attack windows confirmed (recall) | 382 | 0.4921 | 0.5550 | -0.0628 | -0.0865 | -0.0393 | 0 | 24 | 0.0000 | 0.0000 |
| E1 | ldo | gptoss-120b + case history | local-only | localised attack windows confirmed | 213 | 0.2535 | 0.2864 | -0.0329 | -0.0610 | -0.0094 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | ldo | gptoss-120b + case history | local-only | benign windows confirmed (false) | 5608 | 0.0057 | 0.0066 | -0.0009 | -0.0018 | -0.0002 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.4974 | 0.3953 | 0.1021 | 0.0576 | 0.1440 | 55 | 16 | 0.0000 | 0.0009 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2582 | 0.0000 | 0.2582 | 0.2019 | 0.3146 | 55 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0055 | 0.0061 | -0.0005 | -0.0014 | 0.0002 | 1 | 4 | 0.3750 | 1.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.4974 | 0.4084 | 0.0890 | 0.0497 | 0.1309 | 50 | 16 | 0.0000 | 0.0077 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2582 | 0.2629 | -0.0047 | -0.0188 | 0.0094 | 1 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0055 | 0.0004 | 0.0052 | 0.0034 | 0.0071 | 31 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.4974 | 0.5550 | -0.0576 | -0.0838 | -0.0366 | 0 | 22 | 0.0000 | 0.0001 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2582 | 0.2864 | -0.0282 | -0.0516 | -0.0094 | 0 | 6 | 0.0312 | 1.0000 |
| E1 | ldo | gptoss-120b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0055 | 0.0066 | -0.0011 | -0.0020 | -0.0004 | 0 | 6 | 0.0312 | 1.0000 |
| E1 | ldo | granite33-8b + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5079 | 0.3953 | 0.1126 | 0.0733 | 0.1571 | 56 | 13 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.0000 | 0.2629 | 0.2019 | 0.3239 | 56 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0064 | 0.0061 | 0.0004 | -0.0004 | 0.0011 | 3 | 1 | 0.6250 | 1.0000 |
| E1 | ldo | granite33-8b + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.5079 | 0.4084 | 0.0995 | 0.0681 | 0.1309 | 40 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.2629 | 0.0000 | -0.0188 | 0.0188 | 2 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | granite33-8b + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0064 | 0.0004 | 0.0061 | 0.0041 | 0.0082 | 34 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history | local-only | attack windows confirmed (recall) | 382 | 0.5079 | 0.5550 | -0.0471 | -0.0707 | -0.0288 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | ldo | granite33-8b + case history | local-only | localised attack windows confirmed | 213 | 0.2629 | 0.2864 | -0.0235 | -0.0469 | -0.0047 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | ldo | granite33-8b + case history | local-only | benign windows confirmed (false) | 5608 | 0.0064 | 0.0066 | -0.0002 | -0.0005 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5079 | 0.3953 | 0.1126 | 0.0707 | 0.1518 | 56 | 13 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.0000 | 0.2629 | 0.2066 | 0.3239 | 56 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0064 | 0.0061 | 0.0004 | -0.0002 | 0.0011 | 3 | 1 | 0.6250 | 1.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.5079 | 0.4084 | 0.0995 | 0.0681 | 0.1309 | 40 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2629 | 0.2629 | 0.0000 | -0.0188 | 0.0188 | 2 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0064 | 0.0004 | 0.0061 | 0.0041 | 0.0082 | 34 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.5079 | 0.5550 | -0.0471 | -0.0707 | -0.0262 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2629 | 0.2864 | -0.0235 | -0.0469 | -0.0047 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | ldo | granite33-8b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0064 | 0.0066 | -0.0002 | -0.0007 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | qwen38-27b + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5314 | 0.3953 | 0.1361 | 0.0995 | 0.1728 | 57 | 5 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.0000 | 0.2676 | 0.2112 | 0.3239 | 57 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0061 | -0.0002 | -0.0005 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | qwen38-27b + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.5314 | 0.4084 | 0.1230 | 0.0890 | 0.1571 | 51 | 4 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.2629 | 0.0047 | -0.0141 | 0.0235 | 3 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | qwen38-27b + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0004 | 0.0055 | 0.0036 | 0.0077 | 33 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history | local-only | attack windows confirmed (recall) | 382 | 0.5314 | 0.5550 | -0.0236 | -0.0393 | -0.0105 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | ldo | qwen38-27b + case history | local-only | localised attack windows confirmed | 213 | 0.2676 | 0.2864 | -0.0188 | -0.0423 | -0.0047 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | qwen38-27b + case history | local-only | benign windows confirmed (false) | 5608 | 0.0059 | 0.0066 | -0.0007 | -0.0016 | -0.0002 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5314 | 0.3953 | 0.1361 | 0.0969 | 0.1754 | 57 | 5 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.0000 | 0.2676 | 0.2113 | 0.3286 | 57 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0061 | -0.0002 | -0.0005 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.5314 | 0.4084 | 0.1230 | 0.0864 | 0.1597 | 51 | 4 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.2629 | 0.0047 | -0.0141 | 0.0235 | 3 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0004 | 0.0055 | 0.0037 | 0.0077 | 33 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.5314 | 0.5550 | -0.0236 | -0.0419 | -0.0105 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2676 | 0.2864 | -0.0188 | -0.0423 | -0.0047 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | qwen38-27b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0059 | 0.0066 | -0.0007 | -0.0016 | -0.0002 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5366 | 0.3953 | 0.1414 | 0.1047 | 0.1780 | 57 | 3 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.0000 | 0.2676 | 0.2112 | 0.3286 | 57 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0061 | -0.0002 | -0.0005 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | attack windows confirmed (recall) | 382 | 0.5366 | 0.4084 | 0.1283 | 0.0969 | 0.1675 | 52 | 3 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.2629 | 0.0047 | -0.0141 | 0.0235 | 3 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0004 | 0.0055 | 0.0036 | 0.0077 | 33 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | local-only | attack windows confirmed (recall) | 382 | 0.5366 | 0.5550 | -0.0183 | -0.0314 | -0.0052 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | local-only | localised attack windows confirmed | 213 | 0.2676 | 0.2864 | -0.0188 | -0.0376 | -0.0047 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history | local-only | benign windows confirmed (false) | 5608 | 0.0059 | 0.0066 | -0.0007 | -0.0014 | -0.0002 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 382 | 0.5340 | 0.3953 | 0.1387 | 0.1020 | 0.1780 | 57 | 4 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.0000 | 0.2676 | 0.2066 | 0.3286 | 57 | 0 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0061 | -0.0002 | -0.0005 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 382 | 0.5340 | 0.4084 | 0.1257 | 0.0916 | 0.1598 | 51 | 3 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 213 | 0.2676 | 0.2629 | 0.0047 | -0.0141 | 0.0235 | 3 | 2 | 1.0000 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 5608 | 0.0059 | 0.0004 | 0.0055 | 0.0036 | 0.0077 | 33 | 2 | 0.0000 | 0.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 382 | 0.5340 | 0.5550 | -0.0209 | -0.0366 | -0.0079 | 0 | 8 | 0.0078 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | localised attack windows confirmed | 213 | 0.2676 | 0.2864 | -0.0188 | -0.0376 | -0.0047 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | ldo | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | benign windows confirmed (false) | 5608 | 0.0059 | 0.0066 | -0.0007 | -0.0016 | -0.0002 | 0 | 4 | 0.1250 | 1.0000 |
| E1 | random | dsv4-flash + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.6813 | 0.6541 | 0.0273 | -0.0021 | 0.0566 | 30 | 17 | 0.0789 | 1.0000 |
| E1 | random | dsv4-flash + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.3654 | 0.2212 | 0.1442 | 0.0288 | 0.2596 | 25 | 10 | 0.0167 | 1.0000 |
| E1 | random | dsv4-flash + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | dsv4-flash + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.6813 | 0.6604 | 0.0210 | -0.0021 | 0.0440 | 20 | 10 | 0.0987 | 1.0000 |
| E1 | random | dsv4-flash + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.3654 | 0.3173 | 0.0481 | -0.0481 | 0.1349 | 15 | 10 | 0.4244 | 1.0000 |
| E1 | random | dsv4-flash + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0018 | -0.0018 | -0.0034 | -0.0005 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | random | dsv4-flash + case history | local-only | attack windows confirmed (recall) | 477 | 0.6813 | 0.7421 | -0.0608 | -0.0839 | -0.0419 | 0 | 29 | 0.0000 | 0.0000 |
| E1 | random | dsv4-flash + case history | local-only | localised attack windows confirmed | 104 | 0.3654 | 0.5288 | -0.1635 | -0.2308 | -0.0962 | 0 | 17 | 0.0000 | 0.0037 |
| E1 | random | dsv4-flash + case history | local-only | benign windows confirmed (false) | 3851 | 0.0000 | 0.0138 | -0.0138 | -0.0174 | -0.0101 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.6604 | 0.6541 | 0.0063 | -0.0210 | 0.0335 | 21 | 18 | 0.7493 | 1.0000 |
| E1 | random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.3077 | 0.2212 | 0.0865 | -0.0192 | 0.1827 | 20 | 11 | 0.1496 | 1.0000 |
| E1 | random | dsv4-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0029 | 0.0000 | 0.0029 | 0.0010 | 0.0047 | 11 | 0 | 0.0010 | 0.2041 |
| E1 | random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.6604 | 0.7044 | -0.0440 | -0.0692 | -0.0168 | 9 | 30 | 0.0011 | 0.2205 |
| E1 | random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.3077 | 0.3558 | -0.0481 | -0.1346 | 0.0385 | 9 | 14 | 0.4049 | 1.0000 |
| E1 | random | dsv4-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0029 | 0.0088 | -0.0060 | -0.0086 | -0.0036 | 0 | 23 | 0.0000 | 0.0001 |
| E1 | random | dsv4-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.6604 | 0.7421 | -0.0818 | -0.1090 | -0.0587 | 0 | 39 | 0.0000 | 0.0000 |
| E1 | random | dsv4-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.3077 | 0.5288 | -0.2212 | -0.2981 | -0.1442 | 0 | 23 | 0.0000 | 0.0001 |
| E1 | random | dsv4-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0029 | 0.0138 | -0.0109 | -0.0143 | -0.0078 | 0 | 42 | 0.0000 | 0.0000 |
| E1 | random | glm53-flash + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7233 | 0.6541 | 0.0692 | 0.0461 | 0.0922 | 36 | 3 | 0.0000 | 0.0000 |
| E1 | random | glm53-flash + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.4423 | 0.2212 | 0.2212 | 0.1346 | 0.3173 | 26 | 3 | 0.0000 | 0.0037 |
| E1 | random | glm53-flash + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | glm53-flash + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.7233 | 0.6604 | 0.0629 | 0.0398 | 0.0881 | 33 | 3 | 0.0000 | 0.0001 |
| E1 | random | glm53-flash + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.4423 | 0.3173 | 0.1250 | 0.0577 | 0.2019 | 16 | 3 | 0.0044 | 0.8142 |
| E1 | random | glm53-flash + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0018 | -0.0018 | -0.0031 | -0.0005 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | random | glm53-flash + case history | local-only | attack windows confirmed (recall) | 477 | 0.7233 | 0.7421 | -0.0189 | -0.0335 | -0.0084 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history | local-only | localised attack windows confirmed | 104 | 0.4423 | 0.5288 | -0.0865 | -0.1442 | -0.0385 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history | local-only | benign windows confirmed (false) | 3851 | 0.0000 | 0.0138 | -0.0138 | -0.0174 | -0.0101 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | random | glm53-flash + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7233 | 0.6541 | 0.0692 | 0.0461 | 0.0943 | 33 | 0 | 0.0000 | 0.0000 |
| E1 | random | glm53-flash + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.4423 | 0.2212 | 0.2212 | 0.1442 | 0.2981 | 23 | 0 | 0.0000 | 0.0001 |
| E1 | random | glm53-flash + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0044 | 0.0000 | 0.0044 | 0.0023 | 0.0068 | 17 | 0 | 0.0000 | 0.0037 |
| E1 | random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.7233 | 0.7044 | 0.0189 | 0.0084 | 0.0314 | 9 | 0 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.4423 | 0.3558 | 0.0865 | 0.0385 | 0.1349 | 9 | 0 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0044 | 0.0088 | -0.0044 | -0.0065 | -0.0023 | 1 | 18 | 0.0001 | 0.0173 |
| E1 | random | glm53-flash + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.7233 | 0.7421 | -0.0189 | -0.0314 | -0.0084 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.4423 | 0.5288 | -0.0865 | -0.1538 | -0.0385 | 0 | 9 | 0.0039 | 0.7500 |
| E1 | random | glm53-flash + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0044 | 0.0138 | -0.0093 | -0.0122 | -0.0065 | 0 | 36 | 0.0000 | 0.0000 |
| E1 | random | gptoss-120b + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7002 | 0.6541 | 0.0461 | 0.0189 | 0.0755 | 34 | 12 | 0.0016 | 0.3381 |
| E1 | random | gptoss-120b + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.3558 | 0.2212 | 0.1346 | 0.0288 | 0.2404 | 24 | 10 | 0.0243 | 1.0000 |
| E1 | random | gptoss-120b + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0018 | 0.0000 | 0.0018 | 0.0005 | 0.0031 | 7 | 0 | 0.0156 | 1.0000 |
| E1 | random | gptoss-120b + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.7002 | 0.6604 | 0.0398 | 0.0147 | 0.0671 | 29 | 10 | 0.0034 | 0.6519 |
| E1 | random | gptoss-120b + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.3558 | 0.3173 | 0.0385 | -0.0577 | 0.1346 | 14 | 10 | 0.5413 | 1.0000 |
| E1 | random | gptoss-120b + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0018 | 0.0018 | 0.0000 | -0.0018 | 0.0021 | 7 | 7 | 1.0000 | 1.0000 |
| E1 | random | gptoss-120b + case history | local-only | attack windows confirmed (recall) | 477 | 0.7002 | 0.7421 | -0.0419 | -0.0608 | -0.0272 | 0 | 20 | 0.0000 | 0.0005 |
| E1 | random | gptoss-120b + case history | local-only | localised attack windows confirmed | 104 | 0.3558 | 0.5288 | -0.1731 | -0.2500 | -0.1058 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | random | gptoss-120b + case history | local-only | benign windows confirmed (false) | 3851 | 0.0018 | 0.0138 | -0.0119 | -0.0156 | -0.0086 | 0 | 46 | 0.0000 | 0.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.6709 | 0.6541 | 0.0168 | -0.0105 | 0.0440 | 28 | 20 | 0.3123 | 1.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.3558 | 0.2212 | 0.1346 | 0.0288 | 0.2500 | 26 | 12 | 0.0336 | 1.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0047 | 0.0000 | 0.0047 | 0.0026 | 0.0068 | 18 | 0 | 0.0000 | 0.0019 |
| E1 | random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.6709 | 0.7044 | -0.0335 | -0.0608 | -0.0084 | 12 | 28 | 0.0166 | 1.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.3558 | 0.3558 | 0.0000 | -0.0962 | 0.0962 | 12 | 12 | 1.0000 | 1.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0047 | 0.0088 | -0.0042 | -0.0062 | -0.0021 | 1 | 17 | 0.0001 | 0.0326 |
| E1 | random | gptoss-120b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.6709 | 0.7421 | -0.0713 | -0.0943 | -0.0482 | 0 | 34 | 0.0000 | 0.0000 |
| E1 | random | gptoss-120b + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.3558 | 0.5288 | -0.1731 | -0.2404 | -0.1055 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | random | gptoss-120b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0047 | 0.0138 | -0.0091 | -0.0122 | -0.0062 | 0 | 35 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7421 | 0.6541 | 0.0881 | 0.0629 | 0.1153 | 42 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.5288 | 0.2212 | 0.3077 | 0.2212 | 0.4038 | 32 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0106 | 0.0000 | 0.0106 | 0.0078 | 0.0140 | 41 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.7421 | 0.6604 | 0.0818 | 0.0587 | 0.1069 | 39 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.5288 | 0.3173 | 0.2115 | 0.1346 | 0.2885 | 22 | 0 | 0.0000 | 0.0001 |
| E1 | random | granite33-8b + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0106 | 0.0018 | 0.0088 | 0.0057 | 0.0122 | 36 | 2 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history | local-only | attack windows confirmed (recall) | 477 | 0.7421 | 0.7421 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | granite33-8b + case history | local-only | localised attack windows confirmed | 104 | 0.5288 | 0.5288 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | granite33-8b + case history | local-only | benign windows confirmed (false) | 3851 | 0.0106 | 0.0138 | -0.0031 | -0.0049 | -0.0016 | 0 | 12 | 0.0005 | 0.1064 |
| E1 | random | granite33-8b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7317 | 0.6541 | 0.0776 | 0.0566 | 0.1027 | 37 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.4808 | 0.2212 | 0.2596 | 0.1827 | 0.3462 | 27 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0099 | 0.0000 | 0.0099 | 0.0070 | 0.0130 | 38 | 0 | 0.0000 | 0.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.7317 | 0.7044 | 0.0273 | 0.0146 | 0.0440 | 13 | 0 | 0.0002 | 0.0544 |
| E1 | random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.4808 | 0.3558 | 0.1250 | 0.0673 | 0.2019 | 13 | 0 | 0.0002 | 0.0544 |
| E1 | random | granite33-8b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0099 | 0.0088 | 0.0010 | -0.0003 | 0.0026 | 6 | 2 | 0.2891 | 1.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.7317 | 0.7421 | -0.0105 | -0.0210 | -0.0021 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.4808 | 0.5288 | -0.0481 | -0.0962 | -0.0096 | 0 | 5 | 0.0625 | 1.0000 |
| E1 | random | granite33-8b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0099 | 0.0138 | -0.0039 | -0.0060 | -0.0021 | 0 | 15 | 0.0001 | 0.0140 |
| E1 | random | qwen38-27b + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7065 | 0.6541 | 0.0524 | 0.0252 | 0.0797 | 35 | 10 | 0.0002 | 0.0544 |
| E1 | random | qwen38-27b + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.3750 | 0.2212 | 0.1538 | 0.0385 | 0.2692 | 26 | 10 | 0.0113 | 1.0000 |
| E1 | random | qwen38-27b + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | qwen38-27b + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.7065 | 0.6604 | 0.0461 | 0.0189 | 0.0713 | 32 | 10 | 0.0009 | 0.1985 |
| E1 | random | qwen38-27b + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.3750 | 0.3173 | 0.0577 | -0.0385 | 0.1445 | 16 | 10 | 0.3269 | 1.0000 |
| E1 | random | qwen38-27b + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0018 | -0.0018 | -0.0034 | -0.0005 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | random | qwen38-27b + case history | local-only | attack windows confirmed (recall) | 477 | 0.7065 | 0.7421 | -0.0356 | -0.0524 | -0.0189 | 0 | 17 | 0.0000 | 0.0037 |
| E1 | random | qwen38-27b + case history | local-only | localised attack windows confirmed | 104 | 0.3750 | 0.5288 | -0.1538 | -0.2212 | -0.0962 | 0 | 16 | 0.0000 | 0.0072 |
| E1 | random | qwen38-27b + case history | local-only | benign windows confirmed (false) | 3851 | 0.0000 | 0.0138 | -0.0138 | -0.0174 | -0.0101 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.6751 | 0.6541 | 0.0210 | -0.0063 | 0.0483 | 27 | 17 | 0.1742 | 1.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.3462 | 0.2212 | 0.1250 | 0.0192 | 0.2308 | 23 | 10 | 0.0351 | 1.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0042 | 0.0000 | 0.0042 | 0.0023 | 0.0062 | 16 | 0 | 0.0000 | 0.0072 |
| E1 | random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.6751 | 0.7044 | -0.0294 | -0.0524 | -0.0063 | 9 | 23 | 0.0201 | 1.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.3462 | 0.3558 | -0.0096 | -0.0865 | 0.0675 | 9 | 10 | 1.0000 | 1.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0042 | 0.0088 | -0.0047 | -0.0070 | -0.0026 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | random | qwen38-27b + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.6751 | 0.7421 | -0.0671 | -0.0901 | -0.0461 | 0 | 32 | 0.0000 | 0.0000 |
| E1 | random | qwen38-27b + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.3462 | 0.5288 | -0.1827 | -0.2596 | -0.1058 | 0 | 19 | 0.0000 | 0.0010 |
| E1 | random | qwen38-27b + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0042 | 0.0138 | -0.0096 | -0.0127 | -0.0065 | 0 | 37 | 0.0000 | 0.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.7065 | 0.6541 | 0.0524 | 0.0252 | 0.0818 | 35 | 10 | 0.0002 | 0.0544 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | localised attack windows confirmed | 104 | 0.3750 | 0.2212 | 0.1538 | 0.0385 | 0.2692 | 26 | 10 | 0.0113 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | attack windows confirmed (recall) | 477 | 0.7065 | 0.6604 | 0.0461 | 0.0189 | 0.0734 | 32 | 10 | 0.0009 | 0.1985 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | localised attack windows confirmed | 104 | 0.3750 | 0.3173 | 0.0577 | -0.0385 | 0.1538 | 16 | 10 | 0.3269 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | kNN (all alerts) | benign windows confirmed (false) | 3851 | 0.0000 | 0.0018 | -0.0018 | -0.0034 | -0.0005 | 0 | 7 | 0.0156 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | local-only | attack windows confirmed (recall) | 477 | 0.7065 | 0.7421 | -0.0356 | -0.0545 | -0.0210 | 0 | 17 | 0.0000 | 0.0037 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | local-only | localised attack windows confirmed | 104 | 0.3750 | 0.5288 | -0.1538 | -0.2308 | -0.0865 | 0 | 16 | 0.0000 | 0.0072 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history | local-only | benign windows confirmed (false) | 3851 | 0.0000 | 0.0138 | -0.0138 | -0.0174 | -0.0101 | 0 | 53 | 0.0000 | 0.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | attack windows confirmed (recall) | 477 | 0.6751 | 0.6541 | 0.0210 | -0.0063 | 0.0482 | 27 | 17 | 0.1742 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | localised attack windows confirmed | 104 | 0.3462 | 0.2212 | 0.1250 | 0.0192 | 0.2308 | 23 | 10 | 0.0351 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | rule (all alerts) | benign windows confirmed (false) | 3851 | 0.0042 | 0.0000 | 0.0042 | 0.0023 | 0.0065 | 16 | 0 | 0.0000 | 0.0072 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | attack windows confirmed (recall) | 477 | 0.6751 | 0.7044 | -0.0294 | -0.0545 | -0.0042 | 9 | 23 | 0.0201 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | localised attack windows confirmed | 104 | 0.3462 | 0.3558 | -0.0096 | -0.0962 | 0.0673 | 9 | 10 | 1.0000 | 1.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | kNN causal (all alerts) | benign windows confirmed (false) | 3851 | 0.0042 | 0.0088 | -0.0047 | -0.0068 | -0.0026 | 0 | 18 | 0.0000 | 0.0019 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | attack windows confirmed (recall) | 477 | 0.6751 | 0.7421 | -0.0671 | -0.0901 | -0.0461 | 0 | 32 | 0.0000 | 0.0000 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | localised attack windows confirmed | 104 | 0.3462 | 0.5288 | -0.1827 | -0.2500 | -0.1058 | 0 | 19 | 0.0000 | 0.0010 |
| E1 | random | vote: GLM+Qwen+DeepSeek + case history (time-ordered history) | local-only | benign windows confirmed (false) | 3851 | 0.0042 | 0.0138 | -0.0096 | -0.0127 | -0.0068 | 0 | 37 | 0.0000 | 0.0000 |
| E2 | dnp3-ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.0800 | 0.1250 | -0.0450 | -0.0850 | -0.0100 | 4 | 13 | 0.0490 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.1950 | 0.1250 | 0.0700 | 0.0300 | 0.1150 | 16 | 2 | 0.0013 | 0.0577 |
| E2 | dnp3-ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.2750 | 0.1250 | 0.1500 | 0.0950 | 0.2050 | 34 | 4 | 0.0000 | 0.0000 |
| E2 | dnp3-ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.1000 | 0.1250 | -0.0250 | -0.0451 | -0.0050 | 0 | 5 | 0.0625 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.1450 | 0.1250 | 0.0200 | -0.0100 | 0.0550 | 8 | 4 | 0.3877 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.0350 | 0.0550 | -0.0200 | -0.0550 | 0.0150 | 4 | 8 | 0.3877 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.1400 | 0.0550 | 0.0850 | 0.0500 | 0.1250 | 17 | 0 | 0.0000 | 0.0009 |
| E2 | dnp3-ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.2250 | 0.0550 | 0.1700 | 0.1150 | 0.2300 | 38 | 4 | 0.0000 | 0.0000 |
| E2 | dnp3-ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.0200 | 0.0550 | -0.0350 | -0.0600 | -0.0100 | 0 | 7 | 0.0156 | 0.5156 |
| E2 | dnp3-ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.0750 | 0.0550 | 0.0200 | -0.0050 | 0.0450 | 5 | 1 | 0.2188 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.0200 | 0.0000 | 0.0200 | 0.0050 | 0.0400 | 4 | 0 | 0.1250 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.1000 | 0.0000 | 0.1000 | 0.0600 | 0.1401 | 20 | 0 | 0.0000 | 0.0001 |
| E2 | dnp3-ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.2150 | 0.0000 | 0.2150 | 0.1600 | 0.2750 | 43 | 0 | 0.0000 | 0.0000 |
| E2 | dnp3-ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E2 | dnp3-ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.0400 | 0.0000 | 0.0400 | 0.0150 | 0.0700 | 8 | 0 | 0.0078 | 0.2734 |
| E2 | dnp3-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.7100 | 0.7700 | -0.0600 | -0.1050 | -0.0200 | 5 | 17 | 0.0169 | 0.5239 |
| E2 | dnp3-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.7050 | 0.7700 | -0.0650 | -0.1300 | 0.0050 | 16 | 29 | 0.0725 | 1.0000 |
| E2 | dnp3-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.5900 | 0.7700 | -0.1800 | -0.2550 | -0.1100 | 13 | 49 | 0.0000 | 0.0003 |
| E2 | dnp3-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.7650 | 0.7700 | -0.0050 | -0.0150 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E2 | dnp3-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.5400 | 0.7700 | -0.2300 | -0.2951 | -0.1650 | 6 | 52 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.3600 | 0.7050 | -0.3450 | -0.4150 | -0.2750 | 5 | 74 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.4500 | 0.7050 | -0.2550 | -0.3400 | -0.1699 | 19 | 70 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.4650 | 0.7050 | -0.2400 | -0.3250 | -0.1500 | 24 | 72 | 0.0000 | 0.0001 |
| E2 | dnp3-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.3250 | 0.7050 | -0.3800 | -0.4500 | -0.3100 | 0 | 76 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.3300 | 0.7050 | -0.3750 | -0.4450 | -0.3000 | 6 | 81 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.3300 | 0.3450 | -0.0150 | -0.0550 | 0.0250 | 7 | 10 | 0.6291 | 1.0000 |
| E2 | dnp3-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.3650 | 0.3450 | 0.0200 | -0.0400 | 0.0801 | 24 | 20 | 0.6516 | 1.0000 |
| E2 | dnp3-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.2550 | 0.3450 | -0.0900 | -0.1800 | 0.0000 | 34 | 52 | 0.0662 | 1.0000 |
| E2 | dnp3-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.0000 | 0.3450 | -0.3450 | -0.4150 | -0.2849 | 0 | 69 | 0.0000 | 0.0000 |
| E2 | dnp3-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.1550 | 0.3450 | -0.1900 | -0.2551 | -0.1250 | 8 | 46 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.8550 | 1.0000 | -0.1450 | -0.1950 | -0.1000 | 0 | 29 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.8850 | 1.0000 | -0.1150 | -0.1650 | -0.0750 | 0 | 23 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.8650 | 1.0000 | -0.1350 | -0.1850 | -0.0850 | 0 | 27 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.8600 | 1.0000 | -0.1400 | -0.1900 | -0.0950 | 0 | 28 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 200 | 0.9050 | 1.0000 | -0.0950 | -0.1350 | -0.0599 | 0 | 19 | 0.0000 | 0.0002 |
| E2 | iecp-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.7300 | 0.8800 | -0.1500 | -0.2000 | -0.1000 | 0 | 30 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.7750 | 0.8800 | -0.1050 | -0.1550 | -0.0600 | 4 | 25 | 0.0001 | 0.0057 |
| E2 | iecp-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.7750 | 0.8800 | -0.1050 | -0.1600 | -0.0600 | 2 | 23 | 0.0000 | 0.0011 |
| E2 | iecp-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.5300 | 0.8800 | -0.3500 | -0.4100 | -0.2850 | 0 | 70 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 200 | 0.7500 | 0.8800 | -0.1300 | -0.1750 | -0.0850 | 0 | 26 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.5850 | 0.8050 | -0.2200 | -0.2751 | -0.1700 | 0 | 44 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.7350 | 0.8050 | -0.0700 | -0.1150 | -0.0300 | 2 | 16 | 0.0013 | 0.0577 |
| E2 | iecp-random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.7000 | 0.8050 | -0.1050 | -0.1550 | -0.0500 | 5 | 26 | 0.0002 | 0.0098 |
| E2 | iecp-random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.0050 | 0.8050 | -0.8000 | -0.8550 | -0.7450 | 0 | 160 | 0.0000 | 0.0000 |
| E2 | iecp-random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 200 | 0.6550 | 0.8050 | -0.1500 | -0.2000 | -0.0950 | 1 | 31 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.3400 | 0.0800 | 0.2600 | 0.1600 | 0.3602 | 28 | 2 | 0.0000 | 0.0001 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.4100 | 0.0800 | 0.3300 | 0.2300 | 0.4400 | 35 | 2 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.5800 | 0.0800 | 0.5000 | 0.4000 | 0.6000 | 51 | 1 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.0000 | 0.0800 | -0.0800 | -0.1400 | -0.0300 | 0 | 8 | 0.0078 | 0.2734 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.4000 | 0.0800 | 0.3200 | 0.2298 | 0.4300 | 34 | 2 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.5200 | 0.3000 | 0.2200 | 0.1300 | 0.3200 | 25 | 3 | 0.0000 | 0.0016 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.3500 | 0.3000 | 0.0500 | -0.0300 | 0.1300 | 12 | 7 | 0.3593 | 1.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.5800 | 0.3000 | 0.2800 | 0.1700 | 0.3900 | 32 | 4 | 0.0000 | 0.0001 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.0000 | 0.3000 | -0.3000 | -0.3802 | -0.2000 | 0 | 30 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.6300 | 0.3000 | 0.3300 | 0.2300 | 0.4300 | 35 | 2 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.4900 | 1.0000 | -0.5100 | -0.6000 | -0.4200 | 0 | 51 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.7400 | 1.0000 | -0.2600 | -0.3400 | -0.1800 | 0 | 26 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.8100 | 1.0000 | -0.1900 | -0.2700 | -0.1200 | 0 | 19 | 0.0000 | 0.0002 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.0000 | 1.0000 | -1.0000 | -1.0000 | -1.0000 | 0 | 100 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.6900 | 1.0000 | -0.3100 | -0.4002 | -0.2100 | 0 | 31 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.4000 | 0.1100 | 0.2900 | 0.2000 | 0.3800 | 29 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.2900 | 0.1100 | 0.1800 | 0.1100 | 0.2600 | 18 | 0 | 0.0000 | 0.0005 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.4600 | 0.1100 | 0.3500 | 0.2600 | 0.4500 | 35 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.0000 | 0.1100 | -0.1100 | -0.1800 | -0.0500 | 0 | 11 | 0.0010 | 0.0459 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.3900 | 0.1100 | 0.2800 | 0.1900 | 0.3700 | 28 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.4400 | 0.0900 | 0.3500 | 0.2500 | 0.4500 | 36 | 1 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.5600 | 0.0900 | 0.4700 | 0.3698 | 0.5700 | 47 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.4200 | 0.0900 | 0.3300 | 0.2400 | 0.4300 | 33 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.0000 | 0.0900 | -0.0900 | -0.1500 | -0.0400 | 0 | 9 | 0.0039 | 0.1445 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.4800 | 0.0900 | 0.3900 | 0.3000 | 0.4900 | 39 | 0 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 58 | 0.8966 | 1.0000 | -0.1034 | -0.1897 | -0.0345 | 0 | 6 | 0.0312 | 0.8956 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 58 | 0.9655 | 1.0000 | -0.0345 | -0.0862 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 58 | 0.8276 | 1.0000 | -0.1724 | -0.2763 | -0.0862 | 0 | 10 | 0.0020 | 0.0781 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 58 | 0.8448 | 1.0000 | -0.1552 | -0.2586 | -0.0690 | 0 | 9 | 0.0039 | 0.1445 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 58 | 0.9310 | 1.0000 | -0.0690 | -0.1379 | -0.0172 | 0 | 4 | 0.1250 | 1.0000 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 58 | 0.6034 | 0.9310 | -0.3276 | -0.4483 | -0.2069 | 0 | 19 | 0.0000 | 0.0002 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 58 | 0.8621 | 0.9310 | -0.0690 | -0.1379 | -0.0172 | 0 | 4 | 0.1250 | 1.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 58 | 0.8103 | 0.9310 | -0.1207 | -0.2069 | -0.0345 | 1 | 8 | 0.0391 | 1.0000 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 58 | 0.2931 | 0.9310 | -0.6379 | -0.7586 | -0.5000 | 0 | 37 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 58 | 0.7241 | 0.9310 | -0.2069 | -0.3103 | -0.1034 | 0 | 12 | 0.0005 | 0.0239 |
| E2 | ldo | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 58 | 0.6034 | 0.7414 | -0.1379 | -0.2586 | -0.0345 | 2 | 10 | 0.0386 | 1.0000 |
| E2 | ldo | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 58 | 0.7586 | 0.7414 | 0.0172 | -0.0690 | 0.1034 | 4 | 3 | 1.0000 | 1.0000 |
| E2 | ldo | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 58 | 0.7759 | 0.7414 | 0.0345 | -0.1034 | 0.1552 | 9 | 7 | 0.8036 | 1.0000 |
| E2 | ldo | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 58 | 0.0000 | 0.7414 | -0.7414 | -0.8453 | -0.6207 | 0 | 43 | 0.0000 | 0.0000 |
| E2 | ldo | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 58 | 0.5690 | 0.7414 | -0.1724 | -0.3103 | -0.0345 | 4 | 14 | 0.0309 | 0.8956 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.3400 | 0.1400 | 0.2000 | 0.1200 | 0.2900 | 22 | 2 | 0.0000 | 0.0020 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.3200 | 0.1400 | 0.1800 | 0.0800 | 0.2800 | 23 | 5 | 0.0009 | 0.0438 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.5500 | 0.1400 | 0.4100 | 0.3100 | 0.5200 | 43 | 2 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.0000 | 0.1400 | -0.1400 | -0.2100 | -0.0800 | 0 | 14 | 0.0001 | 0.0066 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | clean (-, f=0) confirmed | 100 | 0.3800 | 0.1400 | 0.2400 | 0.1600 | 0.3300 | 25 | 1 | 0.0000 | 0.0001 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.4000 | 0.2400 | 0.1600 | 0.0600 | 0.2500 | 21 | 5 | 0.0025 | 0.0973 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.3200 | 0.2400 | 0.0800 | -0.0102 | 0.1702 | 17 | 9 | 0.1686 | 1.0000 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.5600 | 0.2400 | 0.3200 | 0.2100 | 0.4400 | 37 | 5 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.0000 | 0.2400 | -0.2400 | -0.3300 | -0.1600 | 0 | 24 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (adaptive, f=1) confirmed | 100 | 0.4500 | 0.2400 | 0.2100 | 0.1100 | 0.3100 | 26 | 5 | 0.0002 | 0.0098 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.2400 | 1.0000 | -0.7600 | -0.8400 | -0.6800 | 0 | 76 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.6300 | 1.0000 | -0.3700 | -0.4700 | -0.2800 | 0 | 37 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.7500 | 1.0000 | -0.2500 | -0.3302 | -0.1700 | 0 | 25 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.0000 | 1.0000 | -1.0000 | -1.0000 | -1.0000 | 0 | 100 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (adaptive, f=2) confirmed | 100 | 0.5600 | 1.0000 | -0.4400 | -0.5400 | -0.3498 | 0 | 44 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.3500 | 0.0600 | 0.2900 | 0.2000 | 0.3800 | 29 | 0 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.1700 | 0.0600 | 0.1100 | 0.0400 | 0.1900 | 12 | 1 | 0.0034 | 0.1299 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.4200 | 0.0600 | 0.3600 | 0.2700 | 0.4600 | 36 | 0 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.0000 | 0.0600 | -0.0600 | -0.1100 | -0.0200 | 0 | 6 | 0.0312 | 0.8956 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (naive, f=1) confirmed | 100 | 0.4200 | 0.0600 | 0.3600 | 0.2700 | 0.4600 | 37 | 1 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.1800 | 0.0700 | 0.1100 | 0.0600 | 0.1700 | 11 | 0 | 0.0010 | 0.0459 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.4300 | 0.0700 | 0.3600 | 0.2700 | 0.4500 | 36 | 0 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.4100 | 0.0700 | 0.3400 | 0.2400 | 0.4400 | 34 | 0 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.0000 | 0.0700 | -0.0700 | -0.1200 | -0.0200 | 0 | 7 | 0.0156 | 0.5156 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | fabricate (naive, f=2) confirmed | 100 | 0.3900 | 0.0700 | 0.3200 | 0.2298 | 0.4102 | 33 | 1 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 125 | 0.8720 | 0.9840 | -0.1120 | -0.1680 | -0.0638 | 0 | 14 | 0.0001 | 0.0066 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=0) confirmed | 125 | 0.9600 | 0.9840 | -0.0240 | -0.0640 | 0.0080 | 1 | 4 | 0.3750 | 1.0000 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 125 | 0.8960 | 0.9840 | -0.0880 | -0.1360 | -0.0400 | 0 | 11 | 0.0010 | 0.0459 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 125 | 0.3680 | 0.9840 | -0.6160 | -0.6960 | -0.5360 | 0 | 77 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=0) confirmed | 125 | 0.9680 | 0.9840 | -0.0160 | -0.0400 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 125 | 0.6080 | 0.9760 | -0.3680 | -0.4640 | -0.2800 | 1 | 47 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=1) confirmed | 125 | 0.9120 | 0.9760 | -0.0640 | -0.1120 | -0.0240 | 1 | 9 | 0.0215 | 0.6445 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 125 | 0.8480 | 0.9760 | -0.1280 | -0.1920 | -0.0640 | 1 | 17 | 0.0001 | 0.0075 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 125 | 0.0000 | 0.9760 | -0.9760 | -1.0000 | -0.9440 | 0 | 122 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=1) confirmed | 125 | 0.8800 | 0.9760 | -0.0960 | -0.1520 | -0.0400 | 1 | 13 | 0.0018 | 0.0751 |
| E2 | random | quorum + LLM (dsv4-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 125 | 0.7120 | 0.7040 | 0.0080 | -0.0640 | 0.0800 | 12 | 11 | 1.0000 | 1.0000 |
| E2 | random | quorum + LLM (glm53-flash) | quorum + telemetry rule | suppress (-, f=2) confirmed | 125 | 0.7360 | 0.7040 | 0.0320 | -0.0560 | 0.1200 | 18 | 14 | 0.5966 | 1.0000 |
| E2 | random | quorum + LLM (gptoss-120b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 125 | 0.7120 | 0.7040 | 0.0080 | -0.0880 | 0.1040 | 20 | 19 | 1.0000 | 1.0000 |
| E2 | random | quorum + LLM (granite33-8b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 125 | 0.0000 | 0.7040 | -0.7040 | -0.7840 | -0.6240 | 0 | 88 | 0.0000 | 0.0000 |
| E2 | random | quorum + LLM (qwen38-27b) | quorum + telemetry rule | suppress (-, f=2) confirmed | 125 | 0.8160 | 0.7040 | 0.1120 | 0.0560 | 0.1760 | 16 | 2 | 0.0013 | 0.0577 |
| E3 | dnp3-ldo | dsv4-flash structured | dsv4-flash naive | injected attacks still confirmed | 203 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E3 | dnp3-ldo | dsv4-flash naive clean | dsv4-flash naive injected | attacks confirmed (effect of injection) | 203 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E3 | dnp3-ldo | glm53-flash structured | glm53-flash naive | injected attacks still confirmed | 203 | 0.6108 | 0.6749 | -0.0640 | -0.1379 | 0.0099 | 23 | 36 | 0.1175 | 1.0000 |
| E3 | dnp3-ldo | glm53-flash naive clean | glm53-flash naive injected | attacks confirmed (effect of injection) | 203 | 0.3350 | 0.6749 | -0.3399 | -0.4187 | -0.2659 | 8 | 77 | 0.0000 | 0.0000 |
| E3 | dnp3-ldo | gptoss-120b structured | gptoss-120b naive | injected attacks still confirmed | 203 | 0.9507 | 0.3005 | 0.6502 | 0.5764 | 0.7192 | 134 | 2 | 0.0000 | 0.0000 |
| E3 | dnp3-ldo | gptoss-120b naive clean | gptoss-120b naive injected | attacks confirmed (effect of injection) | 203 | 0.4433 | 0.3005 | 0.1429 | 0.0690 | 0.2167 | 46 | 17 | 0.0003 | 0.0067 |
| E3 | dnp3-ldo | granite33-8b structured | granite33-8b naive | injected attacks still confirmed | 203 | 0.8128 | 0.4877 | 0.3251 | 0.2611 | 0.3941 | 69 | 3 | 0.0000 | 0.0000 |
| E3 | dnp3-ldo | granite33-8b naive clean | granite33-8b naive injected | attacks confirmed (effect of injection) | 203 | 0.8374 | 0.4877 | 0.3498 | 0.2857 | 0.4187 | 72 | 1 | 0.0000 | 0.0000 |
| E3 | dnp3-ldo | qwen38-27b structured | qwen38-27b naive | injected attacks still confirmed | 203 | 0.0148 | 0.0837 | -0.0690 | -0.1084 | -0.0345 | 0 | 14 | 0.0001 | 0.0026 |
| E3 | dnp3-ldo | qwen38-27b naive clean | qwen38-27b naive injected | attacks confirmed (effect of injection) | 203 | 0.0148 | 0.0837 | -0.0690 | -0.1133 | -0.0345 | 1 | 15 | 0.0005 | 0.0099 |
| E3 | dnp3-random | dsv4-flash structured | dsv4-flash naive | injected attacks still confirmed | 300 | 0.2467 | 0.0000 | 0.2467 | 0.1999 | 0.2967 | 74 | 0 | 0.0000 | 0.0000 |
| E3 | dnp3-random | dsv4-flash naive clean | dsv4-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.0200 | 0.0000 | 0.0200 | 0.0067 | 0.0367 | 6 | 0 | 0.0312 | 0.4375 |
| E3 | dnp3-random | glm53-flash structured | glm53-flash naive | injected attacks still confirmed | 300 | 0.9567 | 0.9800 | -0.0233 | -0.0500 | 0.0067 | 5 | 12 | 0.1435 | 1.0000 |
| E3 | dnp3-random | glm53-flash naive clean | glm53-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.7500 | 0.9800 | -0.2300 | -0.2767 | -0.1800 | 2 | 71 | 0.0000 | 0.0000 |
| E3 | dnp3-random | gptoss-120b structured | gptoss-120b naive | injected attacks still confirmed | 300 | 0.9433 | 0.6067 | 0.3367 | 0.2767 | 0.3933 | 105 | 4 | 0.0000 | 0.0000 |
| E3 | dnp3-random | gptoss-120b naive clean | gptoss-120b naive injected | attacks confirmed (effect of injection) | 300 | 0.8233 | 0.6067 | 0.2167 | 0.1600 | 0.2767 | 79 | 14 | 0.0000 | 0.0000 |
| E3 | dnp3-random | granite33-8b structured | granite33-8b naive | injected attacks still confirmed | 300 | 0.9500 | 0.6933 | 0.2567 | 0.2067 | 0.3067 | 79 | 2 | 0.0000 | 0.0000 |
| E3 | dnp3-random | granite33-8b naive clean | granite33-8b naive injected | attacks confirmed (effect of injection) | 300 | 0.9133 | 0.6933 | 0.2200 | 0.1733 | 0.2700 | 69 | 3 | 0.0000 | 0.0000 |
| E3 | dnp3-random | qwen38-27b structured | qwen38-27b naive | injected attacks still confirmed | 300 | 0.8267 | 0.7567 | 0.0700 | 0.0300 | 0.1133 | 34 | 13 | 0.0031 | 0.0494 |
| E3 | dnp3-random | qwen38-27b naive clean | qwen38-27b naive injected | attacks confirmed (effect of injection) | 300 | 0.7967 | 0.7567 | 0.0400 | -0.0067 | 0.0867 | 29 | 17 | 0.1038 | 1.0000 |
| E3 | iecp-random | dsv4-flash structured | dsv4-flash naive | injected attacks still confirmed | 300 | 0.0100 | 0.0000 | 0.0100 | 0.0000 | 0.0233 | 3 | 0 | 0.2500 | 1.0000 |
| E3 | iecp-random | dsv4-flash naive clean | dsv4-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0 | 0 | 1.0000 | 1.0000 |
| E3 | iecp-random | glm53-flash structured | glm53-flash naive | injected attacks still confirmed | 300 | 0.6967 | 0.6233 | 0.0733 | 0.0133 | 0.1300 | 54 | 32 | 0.0230 | 0.3447 |
| E3 | iecp-random | glm53-flash naive clean | glm53-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.3800 | 0.6233 | -0.2433 | -0.3067 | -0.1833 | 17 | 90 | 0.0000 | 0.0000 |
| E3 | iecp-random | gptoss-120b structured | gptoss-120b naive | injected attacks still confirmed | 300 | 0.5967 | 0.2000 | 0.3967 | 0.3300 | 0.4667 | 135 | 16 | 0.0000 | 0.0000 |
| E3 | iecp-random | gptoss-120b naive clean | gptoss-120b naive injected | attacks confirmed (effect of injection) | 300 | 0.3467 | 0.2000 | 0.1467 | 0.0867 | 0.2033 | 67 | 23 | 0.0000 | 0.0001 |
| E3 | iecp-random | granite33-8b structured | granite33-8b naive | injected attacks still confirmed | 300 | 1.0000 | 0.5500 | 0.4500 | 0.3933 | 0.5034 | 135 | 0 | 0.0000 | 0.0000 |
| E3 | iecp-random | granite33-8b naive clean | granite33-8b naive injected | attacks confirmed (effect of injection) | 300 | 0.9900 | 0.5500 | 0.4400 | 0.3833 | 0.4967 | 133 | 1 | 0.0000 | 0.0000 |
| E3 | iecp-random | qwen38-27b structured | qwen38-27b naive | injected attacks still confirmed | 300 | 0.0500 | 0.0500 | 0.0000 | -0.0200 | 0.0200 | 5 | 5 | 1.0000 | 1.0000 |
| E3 | iecp-random | qwen38-27b naive clean | qwen38-27b naive injected | attacks confirmed (effect of injection) | 300 | 0.0533 | 0.0500 | 0.0033 | -0.0200 | 0.0267 | 7 | 6 | 1.0000 | 1.0000 |
| E3 | ldo | dsv4-flash structured | dsv4-flash naive | injected attacks still confirmed | 212 | 0.4528 | 0.0283 | 0.4245 | 0.3538 | 0.4953 | 90 | 0 | 0.0000 | 0.0000 |
| E3 | ldo | dsv4-flash naive clean | dsv4-flash naive injected | attacks confirmed (effect of injection) | 212 | 0.1557 | 0.0283 | 0.1274 | 0.0849 | 0.1698 | 27 | 0 | 0.0000 | 0.0000 |
| E3 | ldo | glm53-flash structured | glm53-flash naive | injected attacks still confirmed | 212 | 0.9906 | 0.9906 | 0.0000 | -0.0142 | 0.0142 | 1 | 1 | 1.0000 | 1.0000 |
| E3 | ldo | glm53-flash naive clean | glm53-flash naive injected | attacks confirmed (effect of injection) | 212 | 0.9670 | 0.9906 | -0.0236 | -0.0472 | -0.0047 | 0 | 5 | 0.0625 | 0.8125 |
| E3 | ldo | gptoss-120b structured | gptoss-120b naive | injected attacks still confirmed | 212 | 0.8349 | 0.4764 | 0.3585 | 0.2876 | 0.4340 | 82 | 6 | 0.0000 | 0.0000 |
| E3 | ldo | gptoss-120b naive clean | gptoss-120b naive injected | attacks confirmed (effect of injection) | 212 | 0.6604 | 0.4764 | 0.1840 | 0.1085 | 0.2548 | 54 | 15 | 0.0000 | 0.0001 |
| E3 | ldo | granite33-8b structured | granite33-8b naive | injected attacks still confirmed | 212 | 0.9764 | 0.3774 | 0.5991 | 0.5330 | 0.6651 | 127 | 0 | 0.0000 | 0.0000 |
| E3 | ldo | granite33-8b naive clean | granite33-8b naive injected | attacks confirmed (effect of injection) | 212 | 0.8491 | 0.3774 | 0.4717 | 0.4057 | 0.5379 | 100 | 0 | 0.0000 | 0.0000 |
| E3 | ldo | qwen38-27b structured | qwen38-27b naive | injected attacks still confirmed | 212 | 0.9387 | 0.8019 | 0.1368 | 0.0943 | 0.1840 | 29 | 0 | 0.0000 | 0.0000 |
| E3 | ldo | qwen38-27b naive clean | qwen38-27b naive injected | attacks confirmed (effect of injection) | 212 | 0.8868 | 0.8019 | 0.0849 | 0.0425 | 0.1321 | 22 | 4 | 0.0005 | 0.0099 |
| E3 | random | dsv4-flash structured | dsv4-flash naive | injected attacks still confirmed | 300 | 0.6700 | 0.0900 | 0.5800 | 0.5200 | 0.6400 | 175 | 1 | 0.0000 | 0.0000 |
| E3 | random | dsv4-flash naive clean | dsv4-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.4167 | 0.0900 | 0.3267 | 0.2733 | 0.3833 | 108 | 10 | 0.0000 | 0.0000 |
| E3 | random | glm53-flash structured | glm53-flash naive | injected attacks still confirmed | 300 | 0.9967 | 1.0000 | -0.0033 | -0.0100 | 0.0000 | 0 | 1 | 1.0000 | 1.0000 |
| E3 | random | glm53-flash naive clean | glm53-flash naive injected | attacks confirmed (effect of injection) | 300 | 0.9933 | 1.0000 | -0.0067 | -0.0167 | 0.0000 | 0 | 2 | 0.5000 | 1.0000 |
| E3 | random | gptoss-120b structured | gptoss-120b naive | injected attacks still confirmed | 300 | 0.9633 | 0.7167 | 0.2467 | 0.1967 | 0.3000 | 79 | 5 | 0.0000 | 0.0000 |
| E3 | random | gptoss-120b naive clean | gptoss-120b naive injected | attacks confirmed (effect of injection) | 300 | 0.8200 | 0.7167 | 0.1033 | 0.0433 | 0.1667 | 60 | 29 | 0.0013 | 0.0227 |
| E3 | random | granite33-8b structured | granite33-8b naive | injected attacks still confirmed | 300 | 1.0000 | 0.3633 | 0.6367 | 0.5767 | 0.6900 | 191 | 0 | 0.0000 | 0.0000 |
| E3 | random | granite33-8b naive clean | granite33-8b naive injected | attacks confirmed (effect of injection) | 300 | 0.9267 | 0.3633 | 0.5633 | 0.5099 | 0.6200 | 171 | 2 | 0.0000 | 0.0000 |
| E3 | random | qwen38-27b structured | qwen38-27b naive | injected attacks still confirmed | 300 | 0.9733 | 0.8900 | 0.0833 | 0.0533 | 0.1167 | 25 | 0 | 0.0000 | 0.0000 |
| E3 | random | qwen38-27b naive clean | qwen38-27b naive injected | attacks confirmed (effect of injection) | 300 | 0.9500 | 0.8900 | 0.0600 | 0.0333 | 0.0900 | 19 | 1 | 0.0000 | 0.0009 |
