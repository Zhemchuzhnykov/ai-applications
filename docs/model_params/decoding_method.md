# Decoding Method

The official documentation is here:
https://www.ibm.com/docs/en/watsonx/saas?topic=prompts-model-parameters-prompting

There are two main decoding methods:
- Greedy Decoding (default one)
- Sampling Decoding

Greedy decoding: Selects the token with the highest probability at each step of the decoding process.

## Sampling decoding
With sampling decoding, the model samples tokens, meaning the model chooses a subset of tokens, and then one token is chosen randomly from this subset to be added to the output text.

Sampling decoding allows using the following parameters - temperature, Top K, Top P - for controlling the creativity and precision of the model output.