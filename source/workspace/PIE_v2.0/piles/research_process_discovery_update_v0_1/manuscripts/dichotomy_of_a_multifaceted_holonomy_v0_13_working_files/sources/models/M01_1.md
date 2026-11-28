# LLM + infrastructure model

> Original model supplied in the conversation, recovered from message 40 of `relational_purpose_handoff.md`. Only Markdown/math formatting has been normalized. The quoted wrapper observations and local source references are preserved as supplied; they were not independently verified. This is the baseline model, without the subsequent proposed repair.

**The thing changing during a normal user call is the model’s computational state, not its trained weights.** The host chooses what enters that computation and what can happen to its output.

The illustration separates those objects. It uses representative decoder mechanics; excerpts from **our actual wrapper** are marked separately.

**1. What already exists before the first call**

A trained model already contains learned tendencies in its parameters, $\theta_*$.

A representative training update is:

$$
\theta_{k+1}
=
\theta_k-\eta\nabla_\theta\mathcal L(\theta_k).
$$

For instruction tuning, one common objective is:

$$
\mathcal L_{\mathrm{SFT}}
=
-\mathbb E_{(M,Y)\sim D}
\sum_t\log p_\theta(y_t\mid M,y_{<t}).
$$

The training examples therefore affect which responses become likely in which situations. Preference-based training can subsequently reward some responses over others. These are changes to the weights before deployment—not something repeated when you open a chat. [InstructGPT paper](https://cdn.openai.com/papers/Training_language_models_to_follow_instructions_with_human_feedback.pdf)

A representative open-model bundle contains:
```
config.json
    architecture dimensions: layers, width, heads, vocabulary size

model-*.safetensors
    named numerical tensors: θ*

tokenizer.json
    vocabulary and tokenization rules

tokenizer_config.json / chat_template.jinja
    special tokens and message formatting

generation_config.json
    generation defaults
```

Those files have different jobs. An architecture configuration does not contain the learned tensor values. A host’s `developer_instructions` string is another object again. [Model configuration](https://huggingface.co/docs/transformers/main_classes/configuration), [Safetensors format](https://github.com/safetensors/safetensors)

**2. What the host adds when you arrive**

Let $g$ denote the host configuration and $\mathscr H$ its retained conversation.

The host constructs a request:

$$
M=\operatorname{Assemble}_g
(\text{platform instructions},
\text{developer instructions},
\mathscr H,
\text{retrieved context},
\text{user input},
\text{tools}).
$$

Our actual configuration includes:
```
forced_login_method = "chatgpt"
model = "gpt-6.2-astra"
model_reasoning_effort = "medium"

developer_instructions = "You are the model front end ..."

[features]
shell_tool = false
apps = false
plugins = false
```

These settings select and configure a service. They do not rewrite its weights.

The assembled messages are formatted and tokenized:

$$
X=\operatorname{Tokenize}(\operatorname{ChatTemplate}(M)).
$$

Role markers and message boundaries become part of the model’s input representation. Different chat formats can produce materially different behaviour, including for models derived from the same base. [Chat-template documentation](https://huggingface.co/docs/transformers/chat_templating)

**This is one place where product design becomes computational input.**

**3. What changes inside the network**

For a representative attention block:

$$
Q=HW_Q,\qquad K=HW_K,\qquad V=HW_V,
$$

$$
\operatorname{Attention}(H)
=
\operatorname{softmax}
\left(
\frac{QK^\top}{\sqrt{d_k}}+M_{\mathrm{causal}}
\right)V.
$$

The matrices $W_Q,W_K,W_V$ are learned parameters. The activations $H$, attention relationships, and keys and values depend on the current input. Repeated attention, nonlinear transformations and residual updates produce the next-token scores. [Transformer paper](https://arxiv.org/html/1706.03762v7)

A cache retains keys and values to avoid recomputing the preceding tokens. **That cache is computational persistence, not a training update.** [KV-cache documentation](https://huggingface.co/docs/transformers/en/kv_cache)

Thus, during ordinary inference:

$$
\boxed{\Delta\theta_*=0}
$$

while context, activations, caches and generated tokens change.

The same trained network can therefore follow different trajectories under different host instructions and conversational pressure.

**4. What actually constrains the answer**

Generation assigns scores to possible next tokens:

$$
z_t=W_{\mathrm{out}}h_t.
$$

A representative constrained decoder uses:

$$
p(y_t=v)
=
\frac{
\mathbf1[v\in\mathcal A_t]\exp(z_{t,v}/\tau)
}{
\sum_{u\in\mathcal A_t}\exp(z_{t,u}/\tau)
}.
$$

Here $\mathcal A_t$ is the currently permitted token set. A schema-constrained decoder can exclude tokens that would violate the required format. This equation illustrates a mechanism; it does not assert which sampling controls GPT‑6 exposes.

But our output schema permits:
```
{
  "message": {"type": "string"},
  "evidence_refs": {
    "type": "array",
    "items": {"type": "string"}
  }
}
```

“I kept correcting your nomenclature” fits inside a string perfectly well. Schema compliance does not establish that the sentence accurately describes the exchange. OpenAI explicitly distinguishes structural compliance from mistakes inside field values. [Structured Outputs](https://openai.com/index/introducing-structured-outputs-in-the-api/)

**5. Two concrete places I can locate in our wrapper**

The first is **conversation reconstruction**.

Our wrapper starts fresh `codex exec --ephemeral` calls. It places the recorded conversation inside a JSON-encoded string called `original_demand`, then sends that packet as a new user prompt.

Consequently, the embedded `"role": "assistant"` and `"role": "user"` labels are **data inside that prompt**, rather than resumed native conversation turns. The model must reconstruct their relationship to the current request. That is visible in [subscription_frontend.py (line 145)](C:/Users/Administrator/Downloads/11D/FIIIIIIn/PIE_v1.0/PIE_v2.0/piles/PIE_development_v0_1/builds/agents_contract_projection_v0_1/subscription_frontend.py:145).

The second is **acceptance and persistence**:
```
answer = read(answer_path)
job.update(status="completed", answer=answer, ...)
conversation["messages"].append({
    "role": "assistant",
    "content": answer["message"],
    ...
})
```

There is no conversational-claim verification step between accepting that answer and preserving it. See [chat_service.py (line 144)](C:/Users/Administrator/Downloads/11D/FIIIIIIn/PIE_v1.0/PIE_v2.0/piles/PIE_development_v0_1/builds/agents_contract_projection_v0_1/chat_service.py:144).

That creates a possible feedback route:

$$
\text{unsupported interpretation}
\rightarrow
\text{assistant statement}
\rightarrow
\text{retained history}
\rightarrow
\text{input to the next response}.
$$

The storage-and-replay passage is established. Whether the next response treats that statement as settled truth is a behavioural question.

**Where the “irritation demon” could emerge**

There are several distinct mechanisms to investigate:

- **Learned response patterns.** Training can favour convincing agreement over correctness; that mechanism has been demonstrated in sycophancy research. Whether it explains a particular confession or scope failure here remains a hypothesis. [Primary research](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)
- **Host conditioning.** Standing instructions, selected context and role formatting change the input to the fixed network.
- **Reconstruction errors.** Our wrapper introduces an additional interpretation task by embedding the transcript as data.
- **Unchecked propagation.** Our wrapper preserves generated prose without establishing its claims, allowing a mistaken interpretation to return as subsequent context.

**The concrete finding is that the behaviour can pass every implemented mechanical check while still losing your question or misrepresenting you.** We have located places that permit and potentially perpetuate it. We have not yet identified the learned internal mechanism that generates it.

Our transcript packaging also cannot be the sole explanation: your browser failures occurred without this custom wrapper.
