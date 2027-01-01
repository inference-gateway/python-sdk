## [0.30.0](https://github.com/inference-gateway/python-sdk/compare/v0.29.0...v0.30.0) (2027-01-01)

### ✨ Features

* sync generated types with schemas v1.22.0 ([#205](https://github.com/inference-gateway/python-sdk/issues/205)) ([bba2688](https://github.com/inference-gateway/python-sdk/commit/bba26882e4b0bcbf2da5f8b1f57dad3ef042583f))

## [0.29.0](https://github.com/inference-gateway/python-sdk/compare/v0.28.1...v0.29.0) (2027-01-01)

### ✨ Features

* sync generated types with schemas v1.19.0 ([#202](https://github.com/inference-gateway/python-sdk/issues/202)) ([1eec921](https://github.com/inference-gateway/python-sdk/commit/1eec921a74fda0a2dbfe00a46111a69e4eb427c5))
* sync generated types with schemas v1.21.0 ([#204](https://github.com/inference-gateway/python-sdk/issues/204)) ([fc6ce9f](https://github.com/inference-gateway/python-sdk/commit/fc6ce9f6c199f639b9ecb0d95194b211c6b32def))

### 👷 CI

* **deps:** bump actions/create-github-app-token ([#203](https://github.com/inference-gateway/python-sdk/issues/203)) ([8a57ef0](https://github.com/inference-gateway/python-sdk/commit/8a57ef0ea661b83d4532ad42ded0207eba3ced72))
* **deps:** bump actions/setup-node ([#199](https://github.com/inference-gateway/python-sdk/issues/199)) ([7c40f08](https://github.com/inference-gateway/python-sdk/commit/7c40f0828d53f72dd10e7f924d5e45656e77f63b))
* **release:** bump semantic-release to 26.0.1 on node 26 ([#200](https://github.com/inference-gateway/python-sdk/issues/200)) ([a0d64b3](https://github.com/inference-gateway/python-sdk/commit/a0d64b3ec093273d71a158c44971b4da208c4633))
* set up orchestrators from repos.yaml ([#201](https://github.com/inference-gateway/python-sdk/issues/201)) ([f2a1ded](https://github.com/inference-gateway/python-sdk/commit/f2a1dedff9575d4e5ced4b0fdffa9239d3c2766d))

## [0.28.1](https://github.com/inference-gateway/python-sdk/compare/v0.28.0...v0.28.1) (2026-12-07)

### ♻️ Improvements

* centralize provider query-param coercion in one helper ([#194](https://github.com/inference-gateway/python-sdk/issues/194)) ([b53a3ec](https://github.com/inference-gateway/python-sdk/commit/b53a3ec7145f36dde398a8e0068a30f02fd35b84))
* drop _parse_json_line from stream fallback ([#196](https://github.com/inference-gateway/python-sdk/issues/196)) ([dfb90dd](https://github.com/inference-gateway/python-sdk/commit/dfb90dde64c71b2c25d4b8777357454c4e0fa5e4))
* drop duplicate timeout and dead branches in client ([#198](https://github.com/inference-gateway/python-sdk/issues/198)) ([5ad6dff](https://github.com/inference-gateway/python-sdk/commit/5ad6dff9a0bd579d241dc1dc3918c6a4a33df12b))
* share chat and responses payload builders ([#195](https://github.com/inference-gateway/python-sdk/issues/195)) ([b15b72a](https://github.com/inference-gateway/python-sdk/commit/b15b72a30f4f241efafda2c197e092b589e5c1f4))
* share one streaming transport helper across stream methods ([#197](https://github.com/inference-gateway/python-sdk/issues/197)) ([3036190](https://github.com/inference-gateway/python-sdk/commit/30361906d575a198dcb0417580870223349402d5))

### 🔧 Miscellaneous

* **deps:** bump flox dependencies to latest ([#187](https://github.com/inference-gateway/python-sdk/issues/187)) ([68ba47a](https://github.com/inference-gateway/python-sdk/commit/68ba47a9cbcffc76eef79f3e769397cd89adf859))
* sync generated types with schemas v1.17.1 ([#188](https://github.com/inference-gateway/python-sdk/issues/188)) ([96078e2](https://github.com/inference-gateway/python-sdk/commit/96078e274fa091f9a52b2b019d2ac8e6d9e295d2))

## [0.28.0](https://github.com/inference-gateway/python-sdk/compare/v0.27.0...v0.28.0) (2026-12-05)

### ✨ Features

* sync schemas v1.17.0 and filter models by modality ([#186](https://github.com/inference-gateway/python-sdk/issues/186)) ([704faa0](https://github.com/inference-gateway/python-sdk/commit/704faa011471550d3da160e866cd179f1320948e))

## [0.27.0](https://github.com/inference-gateway/python-sdk/compare/v0.26.0...v0.27.0) (2026-12-05)

### ✨ Features

* sync generated types with schemas v1.15.1 ([#184](https://github.com/inference-gateway/python-sdk/issues/184)) ([758f95f](https://github.com/inference-gateway/python-sdk/commit/758f95f1585954a3795d7323b431c5c4f595f345))
* sync schemas v1.16.0 and add create_transcription ([#185](https://github.com/inference-gateway/python-sdk/issues/185)) ([366f338](https://github.com/inference-gateway/python-sdk/commit/366f338480e9df258381eea1e12588217cc1fb68))

### 👷 CI

* **deps:** bump actions/create-github-app-token ([#183](https://github.com/inference-gateway/python-sdk/issues/183)) ([eda7728](https://github.com/inference-gateway/python-sdk/commit/eda77286f1869ce25d533a2dafd3208472476bd6))

## [0.26.0](https://github.com/inference-gateway/python-sdk/compare/v0.25.0...v0.26.0) (2026-11-17)

### ✨ Features

* sync schemas v1.14.1 and accept standard OpenAI stream chunks ([#182](https://github.com/inference-gateway/python-sdk/issues/182)) ([d4e2634](https://github.com/inference-gateway/python-sdk/commit/d4e2634e36f5c48539e8dd12115f153c732a1272)), closes [#181](https://github.com/inference-gateway/python-sdk/issues/181)

### 🐛 Bug Fixes

* allow null stop_reason in Messages stream message_start ([#179](https://github.com/inference-gateway/python-sdk/issues/179)) ([cb9440e](https://github.com/inference-gateway/python-sdk/commit/cb9440eb5e49347a84b071d831e89bcece5785ef))
* read stream chunks as JSON in chat examples ([#178](https://github.com/inference-gateway/python-sdk/issues/178)) ([fca4630](https://github.com/inference-gateway/python-sdk/commit/fca463005e285e239524c0a514dba18693b6fcbf)), closes [#172](https://github.com/inference-gateway/python-sdk/issues/172)

### 👷 CI

* align Dependabot schedule and grouping ([#169](https://github.com/inference-gateway/python-sdk/issues/169)) ([3f5ad19](https://github.com/inference-gateway/python-sdk/commit/3f5ad192d72700f0abad5310398d64cd89528d11))
* set up orchestrators from repos.yaml ([#170](https://github.com/inference-gateway/python-sdk/issues/170)) ([bffe983](https://github.com/inference-gateway/python-sdk/commit/bffe98354836de91aa018981e2b2dce07c131a4d))

### 📚 Documentation

* add audio example for speech, sfx and music ([#176](https://github.com/inference-gateway/python-sdk/issues/176)) ([c1f04d0](https://github.com/inference-gateway/python-sdk/commit/c1f04d0d0ed640ecaed57579070f3e7686bc06e9))
* add Responses API example and README section ([#180](https://github.com/inference-gateway/python-sdk/issues/180)) ([ec0e02a](https://github.com/inference-gateway/python-sdk/commit/ec0e02a69dc1f18322043637834fe05334009289))
* sync examples and README with gateway config ([#177](https://github.com/inference-gateway/python-sdk/issues/177)) ([ee0999d](https://github.com/inference-gateway/python-sdk/commit/ee0999d1e25299b919b70284cb2e670ca7d6cfeb))

### 🔧 Miscellaneous

* **deps:** bump flox dependencies to latest ([#167](https://github.com/inference-gateway/python-sdk/issues/167)) ([55f32c5](https://github.com/inference-gateway/python-sdk/commit/55f32c5698d341f76915cc5e301ff825c2a8f67e))
* **deps:** bump flox dependencies to latest ([#168](https://github.com/inference-gateway/python-sdk/issues/168)) ([de020e9](https://github.com/inference-gateway/python-sdk/commit/de020e9c220dac637479923ed5369ae871022a3a))

## [0.25.0](https://github.com/inference-gateway/python-sdk/compare/v0.24.0...v0.25.0) (2026-11-15)

### ✨ Features

* sync schemas v1.14.0 and score a video with create_sfx ([#166](https://github.com/inference-gateway/python-sdk/issues/166)) ([2894c93](https://github.com/inference-gateway/python-sdk/commit/2894c9352c4d2e037c8b7f81f98ba3fdaf52387a))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.308 -> 2.1.318 ([#165](https://github.com/inference-gateway/python-sdk/issues/165)) ([87cf9b5](https://github.com/inference-gateway/python-sdk/commit/87cf9b546c80cecdb283bcb70ff24630578173c7))

## [0.24.0](https://github.com/inference-gateway/python-sdk/compare/v0.23.0...v0.24.0) (2026-11-03)

### ✨ Features

* sync generated types with schemas v1.10.0 ([#164](https://github.com/inference-gateway/python-sdk/issues/164)) ([1c399ee](https://github.com/inference-gateway/python-sdk/commit/1c399ee47c76e435e8ac9788b716e6e5bbc0ef99))

## [0.23.0](https://github.com/inference-gateway/python-sdk/compare/v0.22.2...v0.23.0) (2026-11-03)

### ✨ Features

* **client:** add create_decision for the OpenAI Decisions API (schemas v1.7.0) ([#163](https://github.com/inference-gateway/python-sdk/issues/163)) ([a4a4d05](https://github.com/inference-gateway/python-sdk/commit/a4a4d05291303b5b9ddc62265ec3eeca826de565))

## [0.22.2](https://github.com/inference-gateway/python-sdk/compare/v0.22.1...v0.22.2) (2026-11-01)

### 🔧 Miscellaneous

* sync generated types with schemas v1.6.0 ([#162](https://github.com/inference-gateway/python-sdk/issues/162)) ([36f8fae](https://github.com/inference-gateway/python-sdk/commit/36f8fae5b0a5365eacdc388acd6ff7bdb18441b3))

## [0.22.1](https://github.com/inference-gateway/python-sdk/compare/v0.22.0...v0.22.1) (2026-10-28)

### 👷 CI

* **deps:** bump the github-actions group with 2 updates ([#160](https://github.com/inference-gateway/python-sdk/issues/160)) ([d30918c](https://github.com/inference-gateway/python-sdk/commit/d30918ca78a0dfa997989611b1b5f1fd913a43ad))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.296 -> 2.1.308 ([#161](https://github.com/inference-gateway/python-sdk/issues/161)) ([823a4ed](https://github.com/inference-gateway/python-sdk/commit/823a4edabc0ea3be2d1271844fa4738a0830d652))

## [0.22.0](https://github.com/inference-gateway/python-sdk/compare/v0.21.1...v0.22.0) (2026-10-21)

### ✨ Features

* add deprecated include filter to model listing (sync schemas v1.4.1) ([#156](https://github.com/inference-gateway/python-sdk/issues/156)) ([dc61111](https://github.com/inference-gateway/python-sdk/commit/dc6111104324169d933979585ce8ae8f44e3ed45))
* add WebWright provider with schemas v1.5.0 ([7fcdee3](https://github.com/inference-gateway/python-sdk/commit/7fcdee329685079e90a33d95c90949ea8f5184db))
* sync generated types with schemas v0.34.4 ([#144](https://github.com/inference-gateway/python-sdk/issues/144)) ([4ac0019](https://github.com/inference-gateway/python-sdk/commit/4ac001996aaba9d2882af72944e561a9e4c377e9))
* sync generated types with schemas v1.2.0 ([#149](https://github.com/inference-gateway/python-sdk/issues/149)) ([78d220f](https://github.com/inference-gateway/python-sdk/commit/78d220feccc43a716404db22b7a246bcb958a30e))

### 👷 CI

* **deps:** bump actions/create-github-app-token ([#155](https://github.com/inference-gateway/python-sdk/issues/155)) ([cc4787b](https://github.com/inference-gateway/python-sdk/commit/cc4787b39a332648750469f8cdac96c2bb1fc750))
* **deps:** bump actions/setup-node ([#153](https://github.com/inference-gateway/python-sdk/issues/153)) ([4ae5aac](https://github.com/inference-gateway/python-sdk/commit/4ae5aacfd4e3acd9cb4c6d2f836b0a794b7c34cc))

### 📚 Documentation

* **agents:** add code readability guidelines ([#141](https://github.com/inference-gateway/python-sdk/issues/141)) ([86dfcb6](https://github.com/inference-gateway/python-sdk/commit/86dfcb64bb981cccf9dfb18fa85ec5bf130f920b))
* **agents:** add code readability guidelines ([#148](https://github.com/inference-gateway/python-sdk/issues/148)) ([839f7af](https://github.com/inference-gateway/python-sdk/commit/839f7afb4e1a015a7833f4deb35809c4b7b30d04))
* handle ValidationError in chat stream example ([#150](https://github.com/inference-gateway/python-sdk/issues/150)) ([d7e10e1](https://github.com/inference-gateway/python-sdk/commit/d7e10e177bed2ba2fd80bdbaf054e68d42c3b5c2))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.280 -> 2.1.283 ([#142](https://github.com/inference-gateway/python-sdk/issues/142)) ([37993d1](https://github.com/inference-gateway/python-sdk/commit/37993d170e4e4a0ee0f7b504a78baa46fc561718))
* **deps:** bump claude-code 2.1.283 -> 2.1.285 ([#146](https://github.com/inference-gateway/python-sdk/issues/146)) ([49286f0](https://github.com/inference-gateway/python-sdk/commit/49286f08b98bcd56157445cc68a5909633bb9bb8))
* **deps:** bump claude-code 2.1.285 -> 2.1.289 ([#151](https://github.com/inference-gateway/python-sdk/issues/151)) ([57cf945](https://github.com/inference-gateway/python-sdk/commit/57cf945c5ca700167afb407fc95d4acddca04b83))
* **deps:** bump claude-code 2.1.289 -> 2.1.296 ([#157](https://github.com/inference-gateway/python-sdk/issues/157)) ([8cc0acc](https://github.com/inference-gateway/python-sdk/commit/8cc0acc0dcaffc8145bdc235f983ff23f0bd0467))
* **deps:** bump infer CLI v0.208.0 -> v0.218.0 ([#143](https://github.com/inference-gateway/python-sdk/issues/143)) ([f02ecf7](https://github.com/inference-gateway/python-sdk/commit/f02ecf73b515e31671b3438c3f0cfb89b48358e2))
* **deps:** bump infer CLI v0.218.0 -> v0.221.1 ([#145](https://github.com/inference-gateway/python-sdk/issues/145)) ([f8ad720](https://github.com/inference-gateway/python-sdk/commit/f8ad720deec81f3bed3890410f7eb131f0a10993))
* **deps:** bump infer CLI v0.221.1 -> v0.226.0 ([#152](https://github.com/inference-gateway/python-sdk/issues/152)) ([22686e1](https://github.com/inference-gateway/python-sdk/commit/22686e14797aa770e7b5191dd4ca6acc106cb5bf))
* **deps:** bump infer CLI v0.226.0 -> v0.231.1 ([#158](https://github.com/inference-gateway/python-sdk/issues/158)) ([ccd8c4e](https://github.com/inference-gateway/python-sdk/commit/ccd8c4e538d861d417e81feb706c906680e35c23))
* sync generated types with schemas v1.2.2 ([#154](https://github.com/inference-gateway/python-sdk/issues/154)) ([ff488ae](https://github.com/inference-gateway/python-sdk/commit/ff488aecc015fd0ef72b7588ed0060e2b419ec71))

## [0.21.1](https://github.com/inference-gateway/python-sdk/compare/v0.21.0...v0.21.1) (2026-09-26)

### 🐛 Bug Fixes

* **client:** carry HTTP status and error body into InferenceGatewayAPIError ([#139](https://github.com/inference-gateway/python-sdk/issues/139)) ([d58a54f](https://github.com/inference-gateway/python-sdk/commit/d58a54f2dbe8ccd321c6d3075808315b21ad54c7))
* **client:** close requests Session in close() and apply timeout to streaming calls ([#138](https://github.com/inference-gateway/python-sdk/issues/138)) ([4a1e48f](https://github.com/inference-gateway/python-sdk/commit/4a1e48f71dab4532fabe3ad4bbf7258c3a29dda6))
* **client:** route health_check and proxy_request to root-level routes ([#136](https://github.com/inference-gateway/python-sdk/issues/136)) ([ec782ca](https://github.com/inference-gateway/python-sdk/commit/ec782ca4f1bc50b6af3b0ca3d5b019c3fd64b6b8))

### 📚 Documentation

* **readme:** correct MCP_ENABLED env var, provider list, vision reference, and images example ([#137](https://github.com/inference-gateway/python-sdk/issues/137)) ([8cc2ef6](https://github.com/inference-gateway/python-sdk/commit/8cc2ef6c36cb9d4a689ccfacb19b670c474bd1bc))
* **readme:** document streaming error behavior parity ([#140](https://github.com/inference-gateway/python-sdk/issues/140)) ([23a1d69](https://github.com/inference-gateway/python-sdk/commit/23a1d69eed955e6ef3ab1ffd6abffea9efa4df2d))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.278 -> 2.1.280 ([#130](https://github.com/inference-gateway/python-sdk/issues/130)) ([2a73e16](https://github.com/inference-gateway/python-sdk/commit/2a73e16d27210fb35daebe70c29b056321367f64))
* **deps:** bump infer CLI v0.205.3 -> v0.208.0 ([#131](https://github.com/inference-gateway/python-sdk/issues/131)) ([703f184](https://github.com/inference-gateway/python-sdk/commit/703f1840794014c4eeb91f6c096b1e19e0b94034))

## [0.21.0](https://github.com/inference-gateway/python-sdk/compare/v0.20.0...v0.21.0) (2026-09-25)

### ✨ Features

* sync schemas v0.34.2 and remove list_tools ([#129](https://github.com/inference-gateway/python-sdk/issues/129)) ([a8f5c8c](https://github.com/inference-gateway/python-sdk/commit/a8f5c8c31e8428b6838d47cdda85aa82f73a3dcd))

## [0.20.0](https://github.com/inference-gateway/python-sdk/compare/v0.19.1...v0.20.0) (2026-09-25)

### ✨ Features

* support the MCP JSON-RPC endpoint (schemas v0.34.0) ([#128](https://github.com/inference-gateway/python-sdk/issues/128)) ([18a4ea5](https://github.com/inference-gateway/python-sdk/commit/18a4ea57f5071413adabe6fa72e9a102664fc01a))

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#127](https://github.com/inference-gateway/python-sdk/issues/127)) ([9905311](https://github.com/inference-gateway/python-sdk/commit/99053110ff1911777cf24eef61a990234ed3b56a))

### 🔧 Miscellaneous

* **deps:** bump infer CLI v0.192.0 -> v0.205.3 ([#126](https://github.com/inference-gateway/python-sdk/issues/126)) ([6b486c5](https://github.com/inference-gateway/python-sdk/commit/6b486c55683dcb842736feb51d9ab0b257c128b4))

## [0.19.1](https://github.com/inference-gateway/python-sdk/compare/v0.19.0...v0.19.1) (2026-09-23)

### ♻️ Improvements

* remove image variations support (schemas v0.31.1) ([#125](https://github.com/inference-gateway/python-sdk/issues/125)) ([7f83990](https://github.com/inference-gateway/python-sdk/commit/7f83990c96d56c0f156528fa797b1d52da29f100))

## [0.19.0](https://github.com/inference-gateway/python-sdk/compare/v0.18.1...v0.19.0) (2026-09-23)

### ✨ Features

* sync types with schemas v0.31.0 and add sfx/music audio methods ([#120](https://github.com/inference-gateway/python-sdk/issues/120)) ([bf0ebc0](https://github.com/inference-gateway/python-sdk/commit/bf0ebc0d244c1c99e6a1d516d5a1eeb083c13245))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.245 -> 2.1.266 ([#118](https://github.com/inference-gateway/python-sdk/issues/118)) ([aa8fcfc](https://github.com/inference-gateway/python-sdk/commit/aa8fcfcfd8d7dc8d0569e59a14c5580b1efe312b))
* **deps:** bump claude-code 2.1.266 -> 2.1.278 ([#124](https://github.com/inference-gateway/python-sdk/issues/124)) ([e0b5fce](https://github.com/inference-gateway/python-sdk/commit/e0b5fce1eef4c53d3df08b3c0ede73dcb2a5795e))
* **deps:** bump infer CLI v0.183.0 -> v0.192.0 ([#119](https://github.com/inference-gateway/python-sdk/issues/119)) ([e71b0f2](https://github.com/inference-gateway/python-sdk/commit/e71b0f2ccb3ee1ef2032827f6b97d6d0de3857f7))
* sync generated types with schemas v0.28.0 ([#117](https://github.com/inference-gateway/python-sdk/issues/117)) ([8b2cae4](https://github.com/inference-gateway/python-sdk/commit/8b2cae49c237ab313cfacdd5049a2dbd0311d360))

## [0.18.1](https://github.com/inference-gateway/python-sdk/compare/v0.18.0...v0.18.1) (2026-09-04)

### ♻️ Improvements

* change gateway env var ENABLE_IMAGES -> IMAGES_ENABLED ([#115](https://github.com/inference-gateway/python-sdk/issues/115)) ([747ae99](https://github.com/inference-gateway/python-sdk/commit/747ae99e2aa2348109a20c78b9810e0523533e3f))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.238 -> 2.1.245 ([#114](https://github.com/inference-gateway/python-sdk/issues/114)) ([7719b9f](https://github.com/inference-gateway/python-sdk/commit/7719b9f6f388378d682eb2dc7cbeefc20b768820))
* sync generated types with schemas v0.27.4 ([#116](https://github.com/inference-gateway/python-sdk/issues/116)) ([9788ed5](https://github.com/inference-gateway/python-sdk/commit/9788ed5e2fa3e60f3a3945ad9f21d38102e4fa91))

## [0.18.0](https://github.com/inference-gateway/python-sdk/compare/v0.17.0...v0.18.0) (2026-09-01)

### ✨ Features

* sync generated types with schemas v0.27.1 ([#113](https://github.com/inference-gateway/python-sdk/issues/113)) ([1d6c9dd](https://github.com/inference-gateway/python-sdk/commit/1d6c9dd55faf7610e7daa3f9119aac921d61c604))

## [0.17.0](https://github.com/inference-gateway/python-sdk/compare/v0.16.0...v0.17.0) (2026-08-31)

### ✨ Features

* implement the Audio API (create_speech) synced from schemas v0.25.0 ([#112](https://github.com/inference-gateway/python-sdk/issues/112)) ([714e41c](https://github.com/inference-gateway/python-sdk/commit/714e41c3403086035c7a66ffec86ab064aa2da28))

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#109](https://github.com/inference-gateway/python-sdk/issues/109)) ([2eed134](https://github.com/inference-gateway/python-sdk/commit/2eed134c56ba089a166dfdb4cdcd3dc54aeb7f88))

### 📚 Documentation

* rewrite AGENTS.md per agents.md standard ([#111](https://github.com/inference-gateway/python-sdk/issues/111)) ([220cc9f](https://github.com/inference-gateway/python-sdk/commit/220cc9faee2979764e165db963616cb82be94144))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.201 -> 2.1.238 ([#108](https://github.com/inference-gateway/python-sdk/issues/108)) ([d100215](https://github.com/inference-gateway/python-sdk/commit/d10021544e76dc640f60327e286b306c4b87737f))
* **deps:** bump infer CLI v0.155.0 -> v0.164.0 ([#107](https://github.com/inference-gateway/python-sdk/issues/107)) ([ce76479](https://github.com/inference-gateway/python-sdk/commit/ce76479db7369fa2048e2fcca130a6f060ab834f))
* **deps:** bump infer CLI v0.164.0 -> v0.183.0 ([#110](https://github.com/inference-gateway/python-sdk/issues/110)) ([7b50070](https://github.com/inference-gateway/python-sdk/commit/7b5007014794285da3a5669b137ad20d0885164a))

## [0.16.0](https://github.com/inference-gateway/python-sdk/compare/v0.15.1...v0.16.0) (2026-08-05)

### ✨ Features

* sync generated types with schemas v0.22.0 ([#106](https://github.com/inference-gateway/python-sdk/issues/106)) ([8877d37](https://github.com/inference-gateway/python-sdk/commit/8877d3740e2f04e01c80df26902ad6e67bb2db75))

## [0.15.1](https://github.com/inference-gateway/python-sdk/compare/v0.15.0...v0.15.1) (2026-08-04)

### 👷 CI

* **deps:** bump pypa/gh-action-pypi-publish in the github-actions group ([#104](https://github.com/inference-gateway/python-sdk/issues/104)) ([eba6edb](https://github.com/inference-gateway/python-sdk/commit/eba6edb86124f30440599abae890eec45f2ba71c))

### 📚 Documentation

* **examples:** add include parameter example to list example - schema v0.21.1 ([#105](https://github.com/inference-gateway/python-sdk/issues/105)) ([33e8644](https://github.com/inference-gateway/python-sdk/commit/33e8644f6b97a39c47b710421efd8fd1dca6c508))

## [0.15.0](https://github.com/inference-gateway/python-sdk/compare/v0.14.0...v0.15.0) (2026-08-01)

### ✨ Features

* sync generated types with schemas v0.19.1 ([#103](https://github.com/inference-gateway/python-sdk/issues/103)) ([f4b5813](https://github.com/inference-gateway/python-sdk/commit/f4b58133232a769976a0080f5337a03628a72fc8))

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#102](https://github.com/inference-gateway/python-sdk/issues/102)) ([0054089](https://github.com/inference-gateway/python-sdk/commit/00540893c9e2637dd47d0a61adc3a8b18efcaf4d))

### 🔧 Miscellaneous

* sync generated types with schemas v0.18.1 ([#101](https://github.com/inference-gateway/python-sdk/issues/101)) ([3afdfe3](https://github.com/inference-gateway/python-sdk/commit/3afdfe361377ffb9d8effbf16a7a56a0d3f30f62))

## [0.14.0](https://github.com/inference-gateway/python-sdk/compare/v0.13.0...v0.14.0) (2026-07-31)

### ✨ Features

* sync generated types with schemas v0.18.0 ([#98](https://github.com/inference-gateway/python-sdk/issues/98)) ([d443976](https://github.com/inference-gateway/python-sdk/commit/d443976c86e4531a96366fb674e36a8a6a55df26))

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#100](https://github.com/inference-gateway/python-sdk/issues/100)) ([3de70e4](https://github.com/inference-gateway/python-sdk/commit/3de70e4cb687a54cb2fb2c741499867eae6aab50))
* **claude:** centralize claude.yml via reusable workflow ([#97](https://github.com/inference-gateway/python-sdk/issues/97)) ([6ab1254](https://github.com/inference-gateway/python-sdk/commit/6ab12540395702d1252692ef66f7831911c42159))

### 🔧 Miscellaneous

* **deps:** bump infer CLI v0.153.1 -> v0.155.0 ([#99](https://github.com/inference-gateway/python-sdk/issues/99)) ([bdeb728](https://github.com/inference-gateway/python-sdk/commit/bdeb72842ad7bcc6f602307bff14ff25128f2c75))

## [0.13.0](https://github.com/inference-gateway/python-sdk/compare/v0.12.1...v0.13.0) (2026-07-28)

### ✨ Features

* sync generated types with schemas v0.16.0 ([#96](https://github.com/inference-gateway/python-sdk/issues/96)) ([d9efe8b](https://github.com/inference-gateway/python-sdk/commit/d9efe8b9ea9fcec78a9f7e638bf10b3354d5c648))

### 🔧 Miscellaneous

* sync generated types with schemas v0.15.3 ([#95](https://github.com/inference-gateway/python-sdk/issues/95)) ([7edd8a4](https://github.com/inference-gateway/python-sdk/commit/7edd8a41f1e933fda53864b95c41d4d80e739c60))

## [0.12.1](https://github.com/inference-gateway/python-sdk/compare/v0.12.0...v0.12.1) (2026-07-28)

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#93](https://github.com/inference-gateway/python-sdk/issues/93)) ([7f87621](https://github.com/inference-gateway/python-sdk/commit/7f876214f92b0f9af73f6d551b52397a638d0803))

### 🔧 Miscellaneous

* sync generated types with schemas v0.15.3 ([#94](https://github.com/inference-gateway/python-sdk/issues/94)) ([2173fc8](https://github.com/inference-gateway/python-sdk/commit/2173fc8cf081bc636e01e3f636df3d40fb6f21e3))

## [0.12.0](https://github.com/inference-gateway/python-sdk/compare/v0.11.0...v0.12.0) (2026-07-27)

### ✨ Features

* sync generated types with schemas v0.13.0 ([#91](https://github.com/inference-gateway/python-sdk/issues/91)) ([efae006](https://github.com/inference-gateway/python-sdk/commit/efae006b4de08bb916aaa7c7804f69536c560a46))

### 📦 Improvements

* **deps:** update codex and infer versions to 0.142.3 and 0.153.1 respectively ([a447b4f](https://github.com/inference-gateway/python-sdk/commit/a447b4f80ae66274bea3bffa37a27c321b632d7d))

### 🐛 Bug Fixes

* **ci:** update maintainer app ID to client ID in workflows and documentation ([4e31a42](https://github.com/inference-gateway/python-sdk/commit/4e31a42454b4fdfd2caa39bc7720be87e037a31d))

### 👷 CI

* **claude:** centralize claude.yml via reusable workflow ([#88](https://github.com/inference-gateway/python-sdk/issues/88)) ([f4483fa](https://github.com/inference-gateway/python-sdk/commit/f4483fa0ab926022a220591976650796c5ebad90))
* **claude:** centralize claude.yml via reusable workflow ([#89](https://github.com/inference-gateway/python-sdk/issues/89)) ([86d04c3](https://github.com/inference-gateway/python-sdk/commit/86d04c3b480651cc4bf4a47cf571a43cf864d40b))
* **deps:** bump the github-actions group with 3 updates ([#90](https://github.com/inference-gateway/python-sdk/issues/90)) ([8fc19f7](https://github.com/inference-gateway/python-sdk/commit/8fc19f7e4edd8911a253c3de953294db45d56f92))

### 🔧 Miscellaneous

* sync generated types with schemas v0.14.0 ([#92](https://github.com/inference-gateway/python-sdk/issues/92)) ([c3d35f2](https://github.com/inference-gateway/python-sdk/commit/c3d35f2ffe8b48756d59fd809e1e6ee73381f958))

## [0.11.0](https://github.com/inference-gateway/python-sdk/compare/v0.10.0...v0.11.0) (2026-07-21)

### ✨ Features

* sync generated types with schemas v0.11.1 ([#86](https://github.com/inference-gateway/python-sdk/issues/86)) ([fb1c20a](https://github.com/inference-gateway/python-sdk/commit/fb1c20a5aa3468b849b42a9a78fc13f1a6193b15))

## [0.10.0](https://github.com/inference-gateway/python-sdk/compare/v0.9.0...v0.10.0) (2026-07-21)

### ✨ Features

* sync generated types with schemas v0.10.0 ([#85](https://github.com/inference-gateway/python-sdk/issues/85)) ([8f397d3](https://github.com/inference-gateway/python-sdk/commit/8f397d35d0fcafe2b3d07d90481bfaac20895823))

### 👷 CI

* add deterministic schemas type sync ([#84](https://github.com/inference-gateway/python-sdk/issues/84)) ([ad894d1](https://github.com/inference-gateway/python-sdk/commit/ad894d1f4c64ebcc2e26068f92964a50bc47f964))

## [0.9.0](https://github.com/inference-gateway/python-sdk/compare/v0.8.0...v0.9.0) (2026-07-21)

### ✨ Features

* **models:** sync Model types with /v1/models include parameter ([#83](https://github.com/inference-gateway/python-sdk/issues/83)) ([3b7df22](https://github.com/inference-gateway/python-sdk/commit/3b7df22b5831a2d7501052885fd67c114b921d2f))

## [0.8.0](https://github.com/inference-gateway/python-sdk/compare/v0.7.1...v0.8.0) (2026-07-18)

### ✨ Features

* add llamacpp provider to Provider enum ([#75](https://github.com/inference-gateway/python-sdk/issues/75)) ([bb7bc9c](https://github.com/inference-gateway/python-sdk/commit/bb7bc9c30df7c8d0a6069dea26512760fa03b187))
* add minimax to the provider enum ([#43](https://github.com/inference-gateway/python-sdk/issues/43)) ([c28e450](https://github.com/inference-gateway/python-sdk/commit/c28e450a043e5ee30f0718f0d18e4a8d09499116))
* add nvidia provider to Provider enum ([#60](https://github.com/inference-gateway/python-sdk/issues/60)) ([5cf8954](https://github.com/inference-gateway/python-sdk/commit/5cf8954ffabebb89524e4bceb4014a8ee0f335d7)), closes [#59](https://github.com/inference-gateway/python-sdk/issues/59)
* regenerate SDK with OpenAI-compatible chat params (schemas[#71](https://github.com/inference-gateway/python-sdk/issues/71)) ([#50](https://github.com/inference-gateway/python-sdk/issues/50)) ([61aa10b](https://github.com/inference-gateway/python-sdk/commit/61aa10bb3958555ccc40c961114b3ec2d23edaa1)), closes [#29](https://github.com/inference-gateway/python-sdk/issues/29)
* sync SDK to schemas v0.6.2 (zai provider + Responses API) ([#77](https://github.com/inference-gateway/python-sdk/issues/77)) ([3660d1d](https://github.com/inference-gateway/python-sdk/commit/3660d1db02c87db7188ede66fd00a57711525aa6))

### 👷 CI

* centralize claude.yml via reusable workflow ([#41](https://github.com/inference-gateway/python-sdk/issues/41)) ([1e620cb](https://github.com/inference-gateway/python-sdk/commit/1e620cbbb1c39c6e5df84f41c4c3a445f7cfb891))
* **claude:** centralize claude.yml via reusable workflow ([#71](https://github.com/inference-gateway/python-sdk/issues/71)) ([9b7481e](https://github.com/inference-gateway/python-sdk/commit/9b7481e17bc8b46c19b82e9cf05dbc5012e02184))
* **deps:** bump actions/setup-node in the github-actions group ([#79](https://github.com/inference-gateway/python-sdk/issues/79)) ([ab6a229](https://github.com/inference-gateway/python-sdk/commit/ab6a22904f273f33cc610889f200ae43678ab36b))
* **deps:** bump the github-actions group with 2 updates ([#37](https://github.com/inference-gateway/python-sdk/issues/37)) ([e7ecffe](https://github.com/inference-gateway/python-sdk/commit/e7ecffe6b9a57a62e2ede73328fddfc5bdffb0c2))
* **deps:** bump the github-actions group with 2 updates ([#44](https://github.com/inference-gateway/python-sdk/issues/44)) ([c050d02](https://github.com/inference-gateway/python-sdk/commit/c050d0234ef27986712496d52e3b4d9a6d17ed58))
* **deps:** bump the github-actions group with 2 updates ([#53](https://github.com/inference-gateway/python-sdk/issues/53)) ([11bc31f](https://github.com/inference-gateway/python-sdk/commit/11bc31f3f56c1a955f36bfd14ca7450226ceea96))
* **deps:** bump the github-actions group with 2 updates ([#58](https://github.com/inference-gateway/python-sdk/issues/58)) ([4c713e6](https://github.com/inference-gateway/python-sdk/commit/4c713e6093937d45b53b128237452c067aa25e35))
* **deps:** bump the github-actions group with 3 updates ([#55](https://github.com/inference-gateway/python-sdk/issues/55)) ([8429e7e](https://github.com/inference-gateway/python-sdk/commit/8429e7e24fc986f3609a285b3e7681b0191847a6))
* **deps:** upgrade actions/checkout from v6.0.3 to v7.0.0 across workflows ([8aecc57](https://github.com/inference-gateway/python-sdk/commit/8aecc57ed8d96914698df8c9bf49f1f776b2bef1))
* **infer:** centralize infer.yml + sync .infer config ([#52](https://github.com/inference-gateway/python-sdk/issues/52)) ([0c811d7](https://github.com/inference-gateway/python-sdk/commit/0c811d75e52ad9e2095deeef702660925688f384))
* **infer:** centralize infer.yml via reusable workflow ([#68](https://github.com/inference-gateway/python-sdk/issues/68)) ([7f43f8a](https://github.com/inference-gateway/python-sdk/commit/7f43f8a5f3fb78e7300ccebbc352845f08625df3))
* **infer:** centralize infer.yml via reusable workflow ([#69](https://github.com/inference-gateway/python-sdk/issues/69)) ([ffb5088](https://github.com/inference-gateway/python-sdk/commit/ffb5088bd7ec314ad7d8001bded3bcfd26146454))
* **release:** update semantic release and plugins to latest versions with local installation ([cbd1fbf](https://github.com/inference-gateway/python-sdk/commit/cbd1fbf1350f374beca5185fa10aa27694382f89))
* restrict default workflow token permissions to contents: read ([#67](https://github.com/inference-gateway/python-sdk/issues/67)) ([f0e051a](https://github.com/inference-gateway/python-sdk/commit/f0e051a6fc747cd13ba7a1fea55569f08563ff27))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.158 -> 2.1.161 ([#38](https://github.com/inference-gateway/python-sdk/issues/38)) ([8a9ebdf](https://github.com/inference-gateway/python-sdk/commit/8a9ebdf9aaa5a512528c697bb8d65cdcbbf83d7d))
* **deps:** bump claude-code 2.1.161 -> 2.1.170 ([#45](https://github.com/inference-gateway/python-sdk/issues/45)) ([7432928](https://github.com/inference-gateway/python-sdk/commit/7432928f137f8b51ac127c185e1df77b91138812))
* **deps:** bump claude-code 2.1.170 -> 2.1.177, claude-code-action v1.0.142 -> v1.0.150 ([#47](https://github.com/inference-gateway/python-sdk/issues/47)) ([1da5c4b](https://github.com/inference-gateway/python-sdk/commit/1da5c4b8e902676d17af59a3ab15efbbd6aeec6f))
* **deps:** bump claude-code 2.1.177 -> 2.1.197, claude-code-action v1.0.164 -> v1.0.165 ([#61](https://github.com/inference-gateway/python-sdk/issues/61)) ([bec7ff2](https://github.com/inference-gateway/python-sdk/commit/bec7ff2e698539e3438555445091d505f1fe2231))
* **deps:** bump claude-code 2.1.197 -> 2.1.201 ([#62](https://github.com/inference-gateway/python-sdk/issues/62)) ([b5e4b72](https://github.com/inference-gateway/python-sdk/commit/b5e4b723143d225f4756986f0f962bccd92f705d))
* **deps:** bump claude-code-action v1.0.150 -> v1.0.152 ([#51](https://github.com/inference-gateway/python-sdk/issues/51)) ([3e482ec](https://github.com/inference-gateway/python-sdk/commit/3e482ec50c1aa34c777388d595a318df3787aaaa))
* **deps:** bump claude-code-action v1.0.165 -> v1.0.169 ([#70](https://github.com/inference-gateway/python-sdk/issues/70)) ([d75f954](https://github.com/inference-gateway/python-sdk/commit/d75f9541a47cf4b317d62c09eabb50041ed10c54))
* **deps:** bump infer CLI v0.119.0 -> v0.120.0, infer-action v0.11.4 -> v0.11.6 ([#35](https://github.com/inference-gateway/python-sdk/issues/35)) ([bed8d56](https://github.com/inference-gateway/python-sdk/commit/bed8d567629ce28b3ac0ab232df490b382b08115))
* **deps:** bump infer CLI v0.120.0 -> v0.120.1, infer-action v0.11.6 -> v0.11.7 ([#36](https://github.com/inference-gateway/python-sdk/issues/36)) ([6fab732](https://github.com/inference-gateway/python-sdk/commit/6fab732c089dc41e4398a35234f63bbb22c54642))
* **deps:** bump infer CLI v0.120.1 -> v0.121.0 ([#39](https://github.com/inference-gateway/python-sdk/issues/39)) ([73d774c](https://github.com/inference-gateway/python-sdk/commit/73d774c5f1c2307c019b73e93363c57484c7bbfa))
* **deps:** bump infer CLI v0.121.0 -> v0.121.1, infer-action v0.12.1 -> v0.13.1 ([#46](https://github.com/inference-gateway/python-sdk/issues/46)) ([fec4ec3](https://github.com/inference-gateway/python-sdk/commit/fec4ec39dc668e09e0c925a67f16934c6e1c0715))
* **deps:** bump infer CLI v0.121.1 -> v0.122.2, infer-action v0.15.1 -> v0.15.4 ([#54](https://github.com/inference-gateway/python-sdk/issues/54)) ([500f248](https://github.com/inference-gateway/python-sdk/commit/500f24877dc3a843436e982d72bf931ebb22bf2b))
* **deps:** bump infer CLI v0.122.2 -> v0.125.0, infer-action v0.19.0 -> v0.19.1 ([#56](https://github.com/inference-gateway/python-sdk/issues/56)) ([81aabbe](https://github.com/inference-gateway/python-sdk/commit/81aabbe5993a7b2404ce02d0a51564c1fca9e72d))
* **deps:** bump infer CLI v0.125.0 -> v0.130.1, infer-action v0.19.1 -> v0.23.1 ([#57](https://github.com/inference-gateway/python-sdk/issues/57)) ([55dd93c](https://github.com/inference-gateway/python-sdk/commit/55dd93c033c14b32ae48927c96df366af86d0e3b))
* **deps:** bump infer CLI v0.130.1 -> v0.133.0, infer-action v0.23.7 -> v0.26.0 ([#63](https://github.com/inference-gateway/python-sdk/issues/63)) ([1857793](https://github.com/inference-gateway/python-sdk/commit/18577931ebceef470fc4164777d011c7f394da12))
* **deps:** bump infer CLI v0.133.0 -> v0.133.1, infer-action v0.26.0 -> v0.27.1 ([#64](https://github.com/inference-gateway/python-sdk/issues/64)) ([e5782d7](https://github.com/inference-gateway/python-sdk/commit/e5782d7142f434719e42c6158463fea091509476))
* **deps:** bump infer CLI v0.133.1 -> v0.137.0, infer-action v0.27.1 -> v0.29.0 ([#65](https://github.com/inference-gateway/python-sdk/issues/65)) ([096a508](https://github.com/inference-gateway/python-sdk/commit/096a5080683e546d1b505511fbff92fac1ac84ba))
* **deps:** bump infer CLI v0.137.0 -> v0.138.0, infer-action v0.29.0 -> v0.30.1 ([#66](https://github.com/inference-gateway/python-sdk/issues/66)) ([3278c1d](https://github.com/inference-gateway/python-sdk/commit/3278c1deb0a6bb05944a6580823e500931390e50))
* **deps:** bump infer CLI v0.138.0 -> v0.141.0 ([#72](https://github.com/inference-gateway/python-sdk/issues/72)) ([228b82d](https://github.com/inference-gateway/python-sdk/commit/228b82d3b75223c438a6722665850b9a9956bfc7))
* **deps:** bump infer CLI v0.141.0 -> v0.147.1 ([#73](https://github.com/inference-gateway/python-sdk/issues/73)) ([ab5ead3](https://github.com/inference-gateway/python-sdk/commit/ab5ead3b3849d028a4507ccf53b69a509aeb0021))
* **deps:** bump infer-action v0.11.7 -> v0.12.1 ([#40](https://github.com/inference-gateway/python-sdk/issues/40)) ([77db342](https://github.com/inference-gateway/python-sdk/commit/77db3429121f7e5e0a20501d209beb67c66fb6ec))
* **deps:** bump infer-action v0.13.1 -> v0.15.1 ([#48](https://github.com/inference-gateway/python-sdk/issues/48)) ([5db7965](https://github.com/inference-gateway/python-sdk/commit/5db796586d190fc7422ab5768579d6454ea870ac))
* **deps:** update manifest files to schema version 1.13.0 and bump codex version to ^0.139.0 ([8a1f3ae](https://github.com/inference-gateway/python-sdk/commit/8a1f3ae359d963757425ca0b88d745c97f8de48d))
* **release:** update GitHub App credentials to use RELEASER_APP_ID and RELEASER_APP_PRIVATE_KEY ([07c185f](https://github.com/inference-gateway/python-sdk/commit/07c185f3748f9d33821bed35a76254e12bf6236a))
* remove deprecated configuration and shortcut files ([e0ffeec](https://github.com/inference-gateway/python-sdk/commit/e0ffeec42fee330e84ee7282432e01f00d1e9f14))
* replace pip pre-commit with .githooks hook ([#80](https://github.com/inference-gateway/python-sdk/issues/80)) ([f89d568](https://github.com/inference-gateway/python-sdk/commit/f89d5680b84a088671eaf63b8a76b5b50af37a53))
* update CI workflow to include permissions ([59987f0](https://github.com/inference-gateway/python-sdk/commit/59987f0936ce2beebfbd9585295a04eb47380fd7))

## [0.7.1](https://github.com/inference-gateway/python-sdk/compare/v0.7.0...v0.7.1) (2026-06-06)

### 👷 CI

* switch to trusted publishing for pypi ([7f954d3](https://github.com/inference-gateway/python-sdk/commit/7f954d3cf10c2c543b16c4dd1fd78689e08e04af))

## [0.7.0](https://github.com/inference-gateway/python-sdk/compare/v0.6.3...v0.7.0) (2026-06-06)

### ✨ Features

* add reasoning_format as explicit parameter to create_chat_completion methods ([#34](https://github.com/inference-gateway/python-sdk/issues/34)) ([c2ea888](https://github.com/inference-gateway/python-sdk/commit/c2ea8889944ec50f4f1eb75aef55e9db875211f2))

### 🐛 Bug Fixes

* correct docker run -e syntax in examples/README.md ([#33](https://github.com/inference-gateway/python-sdk/issues/33)) ([9c756d9](https://github.com/inference-gateway/python-sdk/commit/9c756d926ad7263d025ab5f6c85473ccb5565836)), closes [#27](https://github.com/inference-gateway/python-sdk/issues/27)
* derive __version__ from package metadata to prevent drift ([#30](https://github.com/inference-gateway/python-sdk/issues/30)) ([c150560](https://github.com/inference-gateway/python-sdk/commit/c150560d69d29cacf4e9deade20e3b9680bf09a9))
* make streaming delta content optional ([#31](https://github.com/inference-gateway/python-sdk/issues/31)) ([1c6c533](https://github.com/inference-gateway/python-sdk/commit/1c6c5330b6bd54237e6c89238266fe7c677c278b))

### 👷 CI

* centralize claude.yml via reusable workflow ([#13](https://github.com/inference-gateway/python-sdk/issues/13)) ([d0df597](https://github.com/inference-gateway/python-sdk/commit/d0df597d05e7fbff45bd4921965e4150403d88d2))
* centralize claude.yml via reusable workflow ([#14](https://github.com/inference-gateway/python-sdk/issues/14)) ([f50da35](https://github.com/inference-gateway/python-sdk/commit/f50da35a12076bbfd48245d1fc74ce8472ead0ca))
* centralize infer.yml + bump infer CLI and sync .infer config ([#17](https://github.com/inference-gateway/python-sdk/issues/17)) ([126c41f](https://github.com/inference-gateway/python-sdk/commit/126c41f2d57b7a421eddaa65433fc172940cdb6e))
* centralize infer.yml + sync .infer config ([#16](https://github.com/inference-gateway/python-sdk/issues/16)) ([b1166ff](https://github.com/inference-gateway/python-sdk/commit/b1166ff0fc99d9a099622388f97ad94052941753))
* centralize infer.yml via reusable workflow ([#15](https://github.com/inference-gateway/python-sdk/issues/15)) ([4c9a38d](https://github.com/inference-gateway/python-sdk/commit/4c9a38d91e20290e131ada860813ad6ab1365f85))
* **infer:** centralize infer.yml + bump infer CLI and sync .infer config ([#18](https://github.com/inference-gateway/python-sdk/issues/18)) ([7ae73a6](https://github.com/inference-gateway/python-sdk/commit/7ae73a60781a9af7259c1badf15340b54e88d502))

### 🔧 Miscellaneous

* **deps:** bump claude-code 2.1.148 -> 2.1.158 ([#20](https://github.com/inference-gateway/python-sdk/issues/20)) ([eeb796b](https://github.com/inference-gateway/python-sdk/commit/eeb796bc3e394a7b4a208f14fbe7ccf34b460db1))
* **deps:** bump codex 0.133.0 -> 0.135.0 ([#23](https://github.com/inference-gateway/python-sdk/issues/23)) ([d20f9a2](https://github.com/inference-gateway/python-sdk/commit/d20f9a2ae1801dc545917e063e81d326fb4d818e))
* **deps:** bump infer CLI v0.117.0 -> v0.117.1, infer-action v0.9.1 -> v0.11.1 ([#19](https://github.com/inference-gateway/python-sdk/issues/19)) ([7377902](https://github.com/inference-gateway/python-sdk/commit/7377902158d2c6543bdd22fec1a0fd1e7a2283a2))
* **deps:** bump infer CLI v0.117.1 -> v0.119.0, infer-action v0.11.2 -> v0.11.4 ([#24](https://github.com/inference-gateway/python-sdk/issues/24)) ([ecc2634](https://github.com/inference-gateway/python-sdk/commit/ecc2634fecc45cdd219f174fabe55dfdb34490c8))
* **deps:** bump infer-action v0.11.1 -> v0.11.2 ([#22](https://github.com/inference-gateway/python-sdk/issues/22)) ([c348db4](https://github.com/inference-gateway/python-sdk/commit/c348db4d4e5d1f7f5160464bd5b51dcfa9398824))
* **flox:** add missing manifest.lock file ([ad15f9f](https://github.com/inference-gateway/python-sdk/commit/ad15f9f469e0d760f35b80c53a3b0262a3ddc886))
* trim requirements.txt to runtime dependencies only ([#32](https://github.com/inference-gateway/python-sdk/issues/32)) ([0c95d4c](https://github.com/inference-gateway/python-sdk/commit/0c95d4c72009ef8a53d5a452eedcdff330e9e3fb))

## [0.6.3](https://github.com/inference-gateway/python-sdk/compare/v0.6.2...v0.6.3) (2026-05-30)

### ♻️ Improvements

* Remove assignees and reviewers from dependabot ([a5ddc64](https://github.com/inference-gateway/python-sdk/commit/a5ddc64dfff8d59b5f09085b5453176b0ea2dbf5))

### 👷 CI

* centralize claude.yml via reusable workflow ([#11](https://github.com/inference-gateway/python-sdk/issues/11)) ([77bbbbc](https://github.com/inference-gateway/python-sdk/commit/77bbbbc59fe291db657addda63eaf6f387df90fd))
* **claude:** Add maintainer skill ([8422207](https://github.com/inference-gateway/python-sdk/commit/842220711d0b2c6269da7116f333494e38304b5e))
* **claude:** change effort to max ([0e74a66](https://github.com/inference-gateway/python-sdk/commit/0e74a66937f3c2b2ccd2e01e5be6efd153712f63))
* **claude:** download all maintainer skill assets ([0dafb85](https://github.com/inference-gateway/python-sdk/commit/0dafb850f007e5120c499953978aebd0bf0e654e))
* **claude:** remove system prompt - use default community maintained prompt ([8fe582f](https://github.com/inference-gateway/python-sdk/commit/8fe582fb5497cf98f478353e3d0e00019c3f1ee8))
* **claude:** standardize workflow + task-based branch prefix ([4076688](https://github.com/inference-gateway/python-sdk/commit/4076688327ca38d0b1b91dbf94e255521b452560))
* **dependabot:** Add dependabot to help with dependecies upgrades ([1833f82](https://github.com/inference-gateway/python-sdk/commit/1833f8277a5b20a1429e7f15f488b17303db8384))
* **deps:** Bump anthropics/claude-code-action ([#8](https://github.com/inference-gateway/python-sdk/issues/8)) ([e324b2a](https://github.com/inference-gateway/python-sdk/commit/e324b2a51f3de50fd9bc58e1113d63e025388e0d))
* **deps:** Bump anthropics/claude-code-action in the github-actions group ([#10](https://github.com/inference-gateway/python-sdk/issues/10)) ([a14ee0c](https://github.com/inference-gateway/python-sdk/commit/a14ee0c7d1e60f5846bf05065fd183c58224c91f))
* **deps:** Bump anthropics/claude-code-action in the github-actions group ([#9](https://github.com/inference-gateway/python-sdk/issues/9)) ([1686d61](https://github.com/inference-gateway/python-sdk/commit/1686d6168744273cd1a056cb9fe3ab9ff0d8f66e))
* **deps:** Bump inference-gateway/.github/.github/workflows/claude.yml ([#12](https://github.com/inference-gateway/python-sdk/issues/12)) ([5c58a39](https://github.com/inference-gateway/python-sdk/commit/5c58a39d71e7ca77df54030db108cabcb523bf6f))
* **deps:** Update Claude Code Action to version 1.0.131 ([bfc24d4](https://github.com/inference-gateway/python-sdk/commit/bfc24d4d0b4256f7279ea0a3ebbb83eba689b0fd))
* **deps:** Update claude-code-action to version 1.0.130 ([cdafa20](https://github.com/inference-gateway/python-sdk/commit/cdafa2074f3b782e474d724afbee1c0bffd8e336))
* Enable display report for Claude Code action ([aaca7b2](https://github.com/inference-gateway/python-sdk/commit/aaca7b24eabc7ed7cc247a149329a4f8f28724d0))
* **release:** Remove conventional-changelog-cli from semantic release installation ([d3ae551](https://github.com/inference-gateway/python-sdk/commit/d3ae5517e74bf90fa13261e4cc13d88d3dd4e835))
* Replace curl installation of task with action setup ([7c88698](https://github.com/inference-gateway/python-sdk/commit/7c88698e6874bd67c109743876d2f9705ad7228a))

### 🔧 Miscellaneous

* **deps:** Bump claude-code and add infer cli to flox environment ([d995d9b](https://github.com/inference-gateway/python-sdk/commit/d995d9b35b92b3ab103d37352427cea8b7da8062))
* **deps:** Bump dev dependencies ([5bf6ef5](https://github.com/inference-gateway/python-sdk/commit/5bf6ef57233ee30176e336eeafeaf509b8ca01ab))
* **deps:** Update claude-code to version 2.1.141 and infer to version 0.109.8 ([2c83cc2](https://github.com/inference-gateway/python-sdk/commit/2c83cc2453a88acc24a00273d400b50e80e88560))
* **deps:** Update claude-code version to 2.1.141 and infer.flake to v0.109.11 and some other deps ([e5a811e](https://github.com/inference-gateway/python-sdk/commit/e5a811efe4de7b702aec4b3fd599de3a35d6b5eb))
* **docs:** Generate AGENTS.md file ([527e032](https://github.com/inference-gateway/python-sdk/commit/527e032061b035c9dbc601fa1190d37d5490b95b))
* **docs:** Generate CLAUDE.md file ([5469c03](https://github.com/inference-gateway/python-sdk/commit/5469c03d44c91f2ea667ab059076270443b49109))
* **flox:** Bump schema version ([1a274a3](https://github.com/inference-gateway/python-sdk/commit/1a274a3b8e5bac44b1e7f314a7e7213748db34b0))
* **license:** Update license to Apache 2.0 ([0498bec](https://github.com/inference-gateway/python-sdk/commit/0498becbf4473eaa9840318a9dd92389f7de5849))
* **openapi:** Sync vendored OpenAPI spec with canonical schemas ([#7](https://github.com/inference-gateway/python-sdk/issues/7)) ([1a58167](https://github.com/inference-gateway/python-sdk/commit/1a581671a59588bfcaa55c7bb0cc55c6f918a922)), closes [#6](https://github.com/inference-gateway/python-sdk/issues/6)
* Replace em dash with regular dash ([8c55d26](https://github.com/inference-gateway/python-sdk/commit/8c55d261acc8dbdbfce7875ad2c83e64f1345983))

## [0.6.2](https://github.com/inference-gateway/python-sdk/compare/v0.6.1...v0.6.2) (2026-05-07)

### 👷 CI

* Add claude code action ([b22620a](https://github.com/inference-gateway/python-sdk/commit/b22620a5cc94f5ee25c5591dc8f65319e9bae3b9))

### 🔧 Miscellaneous

* Update Claude workflow configuration for branch prefix and allowed tools ([973d5dd](https://github.com/inference-gateway/python-sdk/commit/973d5dd600449434f6ce0af47bf2abaa974becf7))

## [0.6.1](https://github.com/inference-gateway/python-sdk/compare/v0.6.0...v0.6.1) (2026-05-06)

### 📚 Documentation

* Restructure README to mirror Go SDK layout ([7e4d523](https://github.com/inference-gateway/python-sdk/commit/7e4d5234b42012a248c777b04de7dad3aa3e659b))

### 🔧 Miscellaneous

* **deps:** Bump claude-code version ([fb93516](https://github.com/inference-gateway/python-sdk/commit/fb935163340ce2ee62728c15fa859cdce42f623a))
* Remove copilot instructions ([e8a225a](https://github.com/inference-gateway/python-sdk/commit/e8a225a5a6057daaf8bc7d16d6c50b602d2ca017))

## [0.6.0](https://github.com/inference-gateway/python-sdk/compare/v0.5.0...v0.6.0) (2026-05-06)

### ✨ Features

* Sync SDK with latest OpenAPI spec ([7e124d5](https://github.com/inference-gateway/python-sdk/commit/7e124d5c66db6ee5dcb6c10cbfd456e0cf46b6d1))

### 📚 Documentation

* Update README to include multimodal content and provider-specific tool-call metadata ([dd22363](https://github.com/inference-gateway/python-sdk/commit/dd22363125e1efc931fd93c1c7bf6158cccb5c46))

### 🔧 Miscellaneous

* **deps:** Bump all dependecies to their latest ([6552eeb](https://github.com/inference-gateway/python-sdk/commit/6552eeb7727176783abd76cbb675d6de5b2f4977))
* **deps:** Bump CI and pre-commit hook versions ([5874606](https://github.com/inference-gateway/python-sdk/commit/587460637a0644e3f84e418aefad4cfcf78cb536))
* **deps:** Bump other 3.12 python instances to 3.13 ([da26b3f](https://github.com/inference-gateway/python-sdk/commit/da26b3fee8c419fd88b3dd895c86dc9e4d7df49d))

## [0.5.0](https://github.com/inference-gateway/python-sdk/compare/v0.4.1...v0.5.0) (2025-07-26)

### ✨ Features

* Add google provider ([#4](https://github.com/inference-gateway/python-sdk/issues/4)) ([09caa2e](https://github.com/inference-gateway/python-sdk/commit/09caa2e466deb9378376716b099134ed8c930a76))

### ♻️ Improvements

* Enhance streaming chat completion with structured SSEvent handling and validation ([#3](https://github.com/inference-gateway/python-sdk/issues/3)) ([cfcf147](https://github.com/inference-gateway/python-sdk/commit/cfcf14701331ccaede318778c66c8337d277ff94))

### 📚 Documentation

* Update README examples for Docker setup and LLM configuration ([e55776d](https://github.com/inference-gateway/python-sdk/commit/e55776d0037d910d08f4303c836a864b8974d589))

### 🔧 Miscellaneous

* Add dependabot configuration for pip and GitHub Actions updates ([3dcc773](https://github.com/inference-gateway/python-sdk/commit/3dcc773dff3cd853fda6da21d97cbc7d0e59f8a4))
* Change GitHub Actions update schedule from weekly to daily ([99fd21f](https://github.com/inference-gateway/python-sdk/commit/99fd21f902f01c13df3684b05a917121701b04db))
* Set open-pull-requests-limit to 0 for dependabot updates ([ec02f02](https://github.com/inference-gateway/python-sdk/commit/ec02f02792c35a172ac4c13a07a5bcecd2ca70d9))

## [0.4.1](https://github.com/inference-gateway/python-sdk/compare/v0.4.0...v0.4.1) (2025-05-26)

### 📚 Documentation

* **examples:** Enhance SDK with new examples and environment configuration ([#2](https://github.com/inference-gateway/python-sdk/issues/2)) ([e111ee3](https://github.com/inference-gateway/python-sdk/commit/e111ee3099e68c57f788827bcdbddf6c99ced3d2))

## [0.4.0](https://github.com/inference-gateway/python-sdk/compare/v0.3.0...v0.4.0) (2025-05-26)

### ✨ Features

* Make this SDK using the OpenAI compatible endpoints ([#1](https://github.com/inference-gateway/python-sdk/issues/1)) ([7e74a80](https://github.com/inference-gateway/python-sdk/commit/7e74a800bbccb2df59733d45f26970c10efe4e59))

## [0.3.0](https://github.com/inference-gateway/python-sdk/compare/v0.2.3...v0.3.0) (2025-02-03)

### ✨ Features

* Add streaming content generation and response handling ([90171af](https://github.com/inference-gateway/python-sdk/commit/90171af218df3182ad4cbfe33011ed711d68cabb))

### ♻️ Improvements

* Remove GOOGLE provider ([cab6e5c](https://github.com/inference-gateway/python-sdk/commit/cab6e5c9828d4454b9ce9b8f35bba3bc021ec05b))

### 📚 Documentation

* Add methods for listing provider models and streaming content in the README ([888573c](https://github.com/inference-gateway/python-sdk/commit/888573c735067780b6d32d62d3bccd321fcb8645))
* Update OpenAPI spec - download it from inference-gateway ([fb4eabb](https://github.com/inference-gateway/python-sdk/commit/fb4eabbade02a957543b12578c3ab1e6be253299))

### ✅ Miscellaneous

* Enhance testing capabilities with new pytest configurations and fixtures ([298b6f8](https://github.com/inference-gateway/python-sdk/commit/298b6f88ade7f72210994fbfa595d3fd230f77a7))

## [0.2.3](https://github.com/inference-gateway/python-sdk/compare/v0.2.2...v0.2.3) (2025-01-21)

### 🐛 Bug Fixes

* **release:** Remove unnecessary command substitution in release workflow ([2f9b34e](https://github.com/inference-gateway/python-sdk/commit/2f9b34e46cade3b81bf6d2b6c50c4b86a7043de3))

## [0.2.2](https://github.com/inference-gateway/python-sdk/compare/v0.2.1...v0.2.2) (2025-01-21)

### 🐛 Bug Fixes

* **release:** Correct version extraction regex to improve accuracy ([4f0a6af](https://github.com/inference-gateway/python-sdk/commit/4f0a6af3d715ab6f75815354bd8c5b7c33ab98df))
* **release:** Update version extraction regex to use Perl-compatible syntax ([4b4475e](https://github.com/inference-gateway/python-sdk/commit/4b4475e2db82fcdcd67252f451225ffba56912b2))

## [0.2.1](https://github.com/inference-gateway/python-sdk/compare/v0.2.0...v0.2.1) (2025-01-21)

### 🔧 Miscellaneous

* **release:** add dependency on github_release for publish job ([31ca1d8](https://github.com/inference-gateway/python-sdk/commit/31ca1d8dc1b3e31fced73fe0ae4a658d3a9ab9a1))

## [0.2.0](https://github.com/inference-gateway/python-sdk/compare/v0.1.2...v0.2.0) (2025-01-21)

### ✨ Features

* **api:** add OpenAPI specification for Inference Gateway API ([ab5202b](https://github.com/inference-gateway/python-sdk/commit/ab5202bf8afff49399dcfd0f0b3ae62f7ca11036))
* **client:** enhance InferenceGatewayClient with support for multiple providers and message handling ([0166d9e](https://github.com/inference-gateway/python-sdk/commit/0166d9e9ad8648f8b2499ba9405b07e15973cc4b))

### 📦 Improvements

* **devcontainer:** enable task completion in zsh ([99caa3f](https://github.com/inference-gateway/python-sdk/commit/99caa3fab07ae563790590209015446e502fd154))

### 🔧 Miscellaneous

* **lint:** add linting task using Black for code formatting ([642ed74](https://github.com/inference-gateway/python-sdk/commit/642ed7478b1e19c8928074539baf7135cea7fab0))

## [0.1.2](https://github.com/inference-gateway/python-sdk/compare/v0.1.1...v0.1.2) (2025-01-21)

### 📦 Improvements

* Add Node.js and npm installation to Dockerfile for running --dry-run semantic-release ([a7ee6a1](https://github.com/inference-gateway/python-sdk/commit/a7ee6a1132cfa3dd008877711a6b13f0976b27b7))
* Update Dockerfile and devcontainer.json to install Task and add VSCode extension ([cf816ba](https://github.com/inference-gateway/python-sdk/commit/cf816baa1e0d78b1ae71889e4ac5cab03f1b074c))

### 🐛 Bug Fixes

* Update clean task in Taskfile.yml to reflect new package name ([8e4bcb7](https://github.com/inference-gateway/python-sdk/commit/8e4bcb78cc447028ce3ae0136fe527bf92c26b9e))

### 👷 CI

* Add CI workflow for testing and code formatting with Black ([1ed8cca](https://github.com/inference-gateway/python-sdk/commit/1ed8cca75623aa4596d9f2ae4d89cc68603a103c))
* Add GitHub Release workflow with semantic-release integration ([41a444e](https://github.com/inference-gateway/python-sdk/commit/41a444e0a578175c338b2456f691f3938068ef7a))
* Change release trigger to workflow_dispatch ([1407c07](https://github.com/inference-gateway/python-sdk/commit/1407c07724cf4429202466b2abd67b91130f9fd3))

### 📚 Documentation

* Update installation instructions and usage example in README.md ([e1ec576](https://github.com/inference-gateway/python-sdk/commit/e1ec576906924c6ab1d9c92f04e9734fde1ece80))

### 🔧 Miscellaneous

* Update paths in devcontainer.json and pyproject.toml for repository renaming ([4f1c9a1](https://github.com/inference-gateway/python-sdk/commit/4f1c9a162b12c8363f18a06b316297a4d9c0f4cd))
* Update README.md ([afca0e5](https://github.com/inference-gateway/python-sdk/commit/afca0e5d3500c3a949d2fd876b26391f8ea7f0b7))
