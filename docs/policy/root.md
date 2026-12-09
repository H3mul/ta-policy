# Root

- [1. Property `Root > deny`](#deny)
  - [1.1. Root > deny > deny items](#deny_items)
- [2. Property `Root > gate`](#gate)
  - [2.1. Property `Root > gate > defaults`](#gate_defaults)
    - [2.1.1. Property `Root > gate > defaults > delete`](#gate_defaults_delete)
    - [2.1.2. Property `Root > gate > defaults > force`](#gate_defaults_force)
    - [2.1.3. Property `Root > gate > defaults > paths`](#gate_defaults_paths)
      - [2.1.3.1. Property `Root > gate > defaults > paths > anyOf > item 0`](#gate_defaults_paths_anyOf_i0)
        - [2.1.3.1.1. Root > gate > defaults > paths > anyOf > item 0 > item 0 items](#gate_defaults_paths_anyOf_i0_items)
      - [2.1.3.2. Property `Root > gate > defaults > paths > anyOf > item 1`](#gate_defaults_paths_anyOf_i1)
    - [2.1.4. Property `Root > gate > defaults > protected`](#gate_defaults_protected)
      - [2.1.4.1. Root > gate > defaults > protected > protected items](#gate_defaults_protected_items)
    - [2.1.5. Property `Root > gate > defaults > refs`](#gate_defaults_refs)
      - [2.1.5.1. Root > gate > defaults > refs > refs items](#gate_defaults_refs_items)
- [3. Property `Root > github_apps`](#github_apps)
  - [3.1. Property `Root > github_apps > pusher`](#github_apps_pusher)
    - [3.1.1. Property `Root > github_apps > pusher > client_id`](#github_apps_pusher_client_id)
    - [3.1.2. Property `Root > github_apps > pusher > slug`](#github_apps_pusher_slug)
  - [3.2. Property `Root > github_apps > reader`](#github_apps_reader)
- [4. Property `Root > limits`](#limits)
  - [4.1. Property `Root > limits > grants_per_day`](#limits_grants_per_day)
  - [4.2. Property `Root > limits > mints_per_day`](#limits_mints_per_day)
- [5. Property `Root > notify`](#notify)
  - [5.1. Property `Root > notify > routes`](#notify_routes)
    - [5.1.1. Root > notify > routes > NotifyRoute](#notify_routes_items)
      - [5.1.1.1. Property `Root > notify > routes > NotifyRoute > channel`](#notify_routes_items_channel)
      - [5.1.1.2. Property `Root > notify > routes > NotifyRoute > repos`](#notify_routes_items_repos)
        - [5.1.1.2.1. Root > notify > routes > NotifyRoute > repos > repos items](#notify_routes_items_repos_items)
- [6. Property `Root > push`](#push)
  - [6.1. Property `Root > push > ci_merge`](#push_ci_merge)
    - [6.1.1. Root > push > ci_merge > ci_merge items](#push_ci_merge_items)
  - [6.2. Property `Root > push > ci_read`](#push_ci_read)
  - [6.3. Property `Root > push > deny`](#push_deny)
    - [6.3.1. Root > push > deny > deny items](#push_deny_items)
  - [6.4. Property `Root > push > max_concurrent`](#push_max_concurrent)
  - [6.5. Property `Root > push > per_day`](#push_per_day)
  - [6.6. Property `Root > push > per_repo_per_day`](#push_per_repo_per_day)
  - [6.7. Property `Root > push > profile`](#push_profile)
    - [6.7.1. Property `Root > push > profile > bypass_admin`](#push_profile_bypass_admin)
    - [6.7.2. Property `Root > push > profile > bypass_mode`](#push_profile_bypass_mode)
    - [6.7.3. Property `Root > push > profile > ci`](#push_profile_ci)
    - [6.7.4. Property `Root > push > profile > namespace`](#push_profile_namespace)
- [7. Property `Root > read`](#read)
  - [7.1. Property `Root > read > adhoc`](#read_adhoc)
    - [7.1.1. Property `Root > read > adhoc > allow`](#read_adhoc_allow)
      - [7.1.1.1. Root > read > adhoc > allow > allow items](#read_adhoc_allow_items)
    - [7.1.2. Property `Root > read > adhoc > max_ttl`](#read_adhoc_max_ttl)
  - [7.2. Property `Root > read > implied`](#read_implied)
  - [7.3. Property `Root > read > standing`](#read_standing)
    - [7.3.1. Property `Root > read > standing > allow`](#read_standing_allow)
      - [7.3.1.1. Root > read > standing > allow > allow items](#read_standing_allow_items)
    - [7.3.2. Property `Root > read > standing > deny`](#read_standing_deny)
      - [7.3.2.1. Root > read > standing > deny > deny items](#read_standing_deny_items)
- [8. Property `Root > schema`](#schema)

**Title:** Root

|                           |             |
| ------------------------- | ----------- |
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** `policy/broker.yaml`: everything that is not per repo, plus the defaults a repo file overrides.

| Property                       | Pattern | Type            | Deprecated | Definition              | Title/Description |
| ------------------------------ | ------- | --------------- | ---------- | ----------------------- | ----------------- |
| - [deny](#deny )               | No      | array of string | No         | -                       | Deny              |
| + [gate](#gate )               | No      | object          | No         | In #/$defs/GateRoot     | GateRoot          |
| - [github_apps](#github_apps ) | No      | object          | No         | In #/$defs/Apps         | Apps              |
| - [limits](#limits )           | No      | object          | No         | In #/$defs/Limits       | Limits            |
| - [notify](#notify )           | No      | object          | No         | In #/$defs/Notify       | Notify            |
| - [push](#push )               | No      | object          | No         | In #/$defs/PushDefaults | PushDefaults      |
| - [read](#read )               | No      | object          | No         | In #/$defs/Read         | Read              |
| + [schema](#schema )           | No      | const           | No         | -                       | Schema            |

## <a name="deny"></a>1. Property `Root > deny`

**Title:** Deny

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Repo patterns the broker refuses for every write route. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
| ------------------------------- | ----------- |
| [deny items](#deny_items)       | -           |

### <a name="deny_items"></a>1.1. Root > deny > deny items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

## <a name="gate"></a>2. Property `Root > gate`

**Title:** GateRoot

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | Yes              |
| **Additional properties** | Not allowed      |
| **Defined in**            | #/$defs/GateRoot |

**Description:** Git gate root policy. Required.

| Property                      | Pattern | Type   | Deprecated | Definition              | Title/Description |
| ----------------------------- | ------- | ------ | ---------- | ----------------------- | ----------------- |
| + [defaults](#gate_defaults ) | No      | object | No         | In #/$defs/GateDefaults | GateDefaults      |

### <a name="gate_defaults"></a>2.1. Property `Root > gate > defaults`

**Title:** GateDefaults

|                           |                      |
| ------------------------- | -------------------- |
| **Type**                  | `object`             |
| **Required**              | Yes                  |
| **Additional properties** | Not allowed          |
| **Defined in**            | #/$defs/GateDefaults |

**Description:** The explicit gate policy every gate repo starts from. Required: a policy without it is refused.

| Property                                 | Pattern | Type            | Deprecated | Definition | Title/Description |
| ---------------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| + [delete](#gate_defaults_delete )       | No      | boolean         | No         | -          | Delete            |
| + [force](#gate_defaults_force )         | No      | boolean         | No         | -          | Force             |
| - [paths](#gate_defaults_paths )         | No      | Combination     | No         | -          | Paths             |
| + [protected](#gate_defaults_protected ) | No      | array of string | No         | -          | Protected         |
| + [refs](#gate_defaults_refs )           | No      | array of string | No         | -          | Refs              |

#### <a name="gate_defaults_delete"></a>2.1.1. Property `Root > gate > defaults > delete`

**Title:** Delete

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether non-protected refs may be deleted. Required.

#### <a name="gate_defaults_force"></a>2.1.2. Property `Root > gate > defaults > force`

**Title:** Force

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether non-protected refs may be force-pushed. Required.

#### <a name="gate_defaults_paths"></a>2.1.3. Property `Root > gate > defaults > paths`

**Title:** Paths

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Where a push may change files: exact files or `dir/` prefixes, checked on every commit the push adds, renames and mode changes counted. Applies to every ref in `refs`. Omitted: inherit the root default (itself omitted means the whole repo). Required when `refs` opens a protected branch. An empty list is refused [paths-empty].

| Any of(Option)                          |
| --------------------------------------- |
| [item 0](#gate_defaults_paths_anyOf_i0) |
| [item 1](#gate_defaults_paths_anyOf_i1) |

##### <a name="gate_defaults_paths_anyOf_i0"></a>2.1.3.1. Property `Root > gate > defaults > paths > anyOf > item 0`

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                     | Description |
| --------------------------------------------------- | ----------- |
| [item 0 items](#gate_defaults_paths_anyOf_i0_items) | -           |

###### <a name="gate_defaults_paths_anyOf_i0_items"></a>2.1.3.1.1. Root > gate > defaults > paths > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="gate_defaults_paths_anyOf_i1"></a>2.1.3.2. Property `Root > gate > defaults > paths > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="gate_defaults_protected"></a>2.1.4. Property `Root > gate > defaults > protected`

**Title:** Protected

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** Protected branches on every gate repo unless its file says otherwise. Required (for example `[$default, release/**]`).

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                   | Description |
| ------------------------------------------------- | ----------- |
| [protected items](#gate_defaults_protected_items) | -           |

##### <a name="gate_defaults_protected_items"></a>2.1.4.1. Root > gate > defaults > protected > protected items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="gate_defaults_refs"></a>2.1.5. Property `Root > gate > defaults > refs`

**Title:** Refs

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** Branches agents may write on every gate repo unless its file says otherwise. Required (for example `[ta/**]`).

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be         | Description |
| --------------------------------------- | ----------- |
| [refs items](#gate_defaults_refs_items) | -           |

##### <a name="gate_defaults_refs_items"></a>2.1.5.1. Root > gate > defaults > refs > refs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

## <a name="github_apps"></a>3. Property `Root > github_apps`

**Title:** Apps

|                           |              |
| ------------------------- | ------------ |
| **Type**                  | `object`     |
| **Required**              | No           |
| **Additional properties** | Not allowed  |
| **Defined in**            | #/$defs/Apps |

**Description:** The GitHub Apps' public identifiers (keys stay in the deployment).

| Property                         | Pattern | Type   | Deprecated | Definition                             | Title/Description |
| -------------------------------- | ------- | ------ | ---------- | -------------------------------------- | ----------------- |
| - [pusher](#github_apps_pusher ) | No      | object | No         | In #/$defs/AppRef                      | AppRef            |
| - [reader](#github_apps_reader ) | No      | object | No         | Same as [pusher](#github_apps_pusher ) | AppRef            |

### <a name="github_apps_pusher"></a>3.1. Property `Root > github_apps > pusher`

**Title:** AppRef

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/AppRef |

**Description:** The App that mints one-repo push tokens and serves the git gate.

| Property                                      | Pattern | Type   | Deprecated | Definition | Title/Description |
| --------------------------------------------- | ------- | ------ | ---------- | ---------- | ----------------- |
| - [client_id](#github_apps_pusher_client_id ) | No      | string | No         | -          | Client Id         |
| - [slug](#github_apps_pusher_slug )           | No      | string | No         | -          | Slug              |

#### <a name="github_apps_pusher_client_id"></a>3.1.1. Property `Root > github_apps > pusher > client_id`

**Title:** Client Id

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |
| **Default**  | `""`     |

**Description:** The App's public client id. Default: empty (the App is off).

#### <a name="github_apps_pusher_slug"></a>3.1.2. Property `Root > github_apps > pusher > slug`

**Title:** Slug

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |
| **Default**  | `""`     |

**Description:** The App's URL name; onboarding finds its installation by it. Default: empty.

### <a name="github_apps_reader"></a>3.2. Property `Root > github_apps > reader`

**Title:** AppRef

|                           |                               |
| ------------------------- | ----------------------------- |
| **Type**                  | `object`                      |
| **Required**              | No                            |
| **Additional properties** | Not allowed                   |
| **Same definition as**    | [pusher](#github_apps_pusher) |

**Description:** The read-only App behind standing and ad hoc reads.

## <a name="limits"></a>4. Property `Root > limits`

**Title:** Limits

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/Limits |

**Description:** Ad hoc grant and mint limits.

| Property                                    | Pattern | Type    | Deprecated | Definition | Title/Description |
| ------------------------------------------- | ------- | ------- | ---------- | ---------- | ----------------- |
| - [grants_per_day](#limits_grants_per_day ) | No      | integer | No         | -          | Grants Per Day    |
| - [mints_per_day](#limits_mints_per_day )   | No      | integer | No         | -          | Mints Per Day     |

### <a name="limits_grants_per_day"></a>4.1. Property `Root > limits > grants_per_day`

**Title:** Grants Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |
| **Default**  | `20`      |

**Description:** Ad hoc grants per rolling 24 hours. Default: 20.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

### <a name="limits_mints_per_day"></a>4.2. Property `Root > limits > mints_per_day`

**Title:** Mints Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |
| **Default**  | `60`      |

**Description:** Ad hoc token mints per rolling 24 hours. Default: 60.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

## <a name="notify"></a>5. Property `Root > notify`

**Title:** Notify

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/Notify |

**Description:** Where pull-request links are posted.

| Property                    | Pattern | Type  | Deprecated | Definition | Title/Description |
| --------------------------- | ------- | ----- | ---------- | ---------- | ----------------- |
| - [routes](#notify_routes ) | No      | array | No         | -          | Routes            |

### <a name="notify_routes"></a>5.1. Property `Root > notify > routes`

**Title:** Routes

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | No      |

**Description:** First matching route wins. Default: none, so every link goes to the controller's default channel.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be     | Description                            |
| ----------------------------------- | -------------------------------------- |
| [NotifyRoute](#notify_routes_items) | One chat route for pull-request links. |

#### <a name="notify_routes_items"></a>5.1.1. Root > notify > routes > NotifyRoute

**Title:** NotifyRoute

|                           |                     |
| ------------------------- | ------------------- |
| **Type**                  | `object`            |
| **Required**              | No                  |
| **Additional properties** | Not allowed         |
| **Defined in**            | #/$defs/NotifyRoute |

**Description:** One chat route for pull-request links.

| Property                                   | Pattern | Type            | Deprecated | Definition | Title/Description |
| ------------------------------------------ | ------- | --------------- | ---------- | ---------- | ----------------- |
| + [channel](#notify_routes_items_channel ) | No      | string          | No         | -          | Channel           |
| + [repos](#notify_routes_items_repos )     | No      | array of string | No         | -          | Repos             |

##### <a name="notify_routes_items_channel"></a>5.1.1.1. Property `Root > notify > routes > NotifyRoute > channel`

**Title:** Channel

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** A Mattermost channel name the controller's bot is in. Required.

| Restrictions                      |                                                                                                                   |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[a-z0-9][a-z0-9_-]{0,63}$``` [Test](https://regex101.com/?regex=%5E%5Ba-z0-9%5D%5Ba-z0-9_-%5D%7B0%2C63%7D%24) |

##### <a name="notify_routes_items_repos"></a>5.1.1.2. Property `Root > notify > routes > NotifyRoute > repos`

**Title:** Repos

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** Repo patterns whose pull-request links go to `channel`. Required.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                 | Description |
| ----------------------------------------------- | ----------- |
| [repos items](#notify_routes_items_repos_items) | -           |

###### <a name="notify_routes_items_repos_items"></a>5.1.1.2.1. Root > notify > routes > NotifyRoute > repos > repos items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

## <a name="push"></a>6. Property `Root > push`

**Title:** PushDefaults

|                           |                      |
| ------------------------- | -------------------- |
| **Type**                  | `object`             |
| **Required**              | No                   |
| **Additional properties** | Not allowed          |
| **Defined in**            | #/$defs/PushDefaults |

**Description:** Push-tier defaults and deny patterns.

| Property                                      | Pattern | Type            | Deprecated | Definition         | Title/Description |
| --------------------------------------------- | ------- | --------------- | ---------- | ------------------ | ----------------- |
| - [ci_merge](#push_ci_merge )                 | No      | array of string | No         | -                  | Ci Merge          |
| - [ci_read](#push_ci_read )                   | No      | boolean         | No         | -                  | Ci Read           |
| - [deny](#push_deny )                         | No      | array of string | No         | -                  | Deny              |
| - [max_concurrent](#push_max_concurrent )     | No      | integer         | No         | -                  | Max Concurrent    |
| - [per_day](#push_per_day )                   | No      | integer         | No         | -                  | Per Day           |
| - [per_repo_per_day](#push_per_repo_per_day ) | No      | integer         | No         | -                  | Per Repo Per Day  |
| - [profile](#push_profile )                   | No      | object          | No         | In #/$defs/Profile | Profile           |

### <a name="push_ci_merge"></a>6.1. Property `Root > push > ci_merge`

**Title:** Ci Merge

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Repo patterns whose spec PRs a CI workflow merges, which only switches off the chat notice. Never matches a critical repo [ci-merge-critical]. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [ci_merge items](#push_ci_merge_items) | -           |

#### <a name="push_ci_merge_items"></a>6.1.1. Root > push > ci_merge > ci_merge items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="push_ci_read"></a>6.2. Property `Root > push > ci_read`

**Title:** Ci Read

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** Whether push tokens also read checks, Actions runs and statuses (the Pusher App must have those permissions); a repo file may override it. Default: false.

### <a name="push_deny"></a>6.3. Property `Root > push > deny`

**Title:** Deny

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Repo patterns refused for every push tier (and the gate). Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be | Description |
| ------------------------------- | ----------- |
| [deny items](#push_deny_items)  | -           |

#### <a name="push_deny_items"></a>6.3.1. Root > push > deny > deny items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="push_max_concurrent"></a>6.4. Property `Root > push > max_concurrent`

**Title:** Max Concurrent

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |
| **Default**  | `4`       |

**Description:** Push tokens live at once. Root only. Default: 4.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

### <a name="push_per_day"></a>6.5. Property `Root > push > per_day`

**Title:** Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |
| **Default**  | `100`     |

**Description:** Push tokens per day across all repos. Root only. Default: 100.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

### <a name="push_per_repo_per_day"></a>6.6. Property `Root > push > per_repo_per_day`

**Title:** Per Repo Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |
| **Default**  | `24`      |

**Description:** Push tokens per repo per day; a repo file may override it. Default: 24.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

### <a name="push_profile"></a>6.7. Property `Root > push > profile`

**Title:** Profile

|                           |                 |
| ------------------------- | --------------- |
| **Type**                  | `object`        |
| **Required**              | No              |
| **Additional properties** | Not allowed     |
| **Defined in**            | #/$defs/Profile |

**Description:** The confinement profile a repo must show before it gets a push token. Root only.

| Property                                      | Pattern | Type             | Deprecated | Definition | Title/Description |
| --------------------------------------------- | ------- | ---------------- | ---------- | ---------- | ----------------- |
| - [bypass_admin](#push_profile_bypass_admin ) | No      | boolean          | No         | -          | Bypass Admin      |
| - [bypass_mode](#push_profile_bypass_mode )   | No      | enum (of string) | No         | -          | Bypass Mode       |
| - [ci](#push_profile_ci )                     | No      | enum (of string) | No         | -          | Ci                |
| - [namespace](#push_profile_namespace )       | No      | string           | No         | -          | Namespace         |

#### <a name="push_profile_bypass_admin"></a>6.7.1. Property `Root > push > profile > bypass_admin`

**Title:** Bypass Admin

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `true`    |

**Description:** Whether the repo admin role may bypass the ruleset so the operator keeps working in the repo. Default: true.

#### <a name="push_profile_bypass_mode"></a>6.7.2. Property `Root > push > profile > bypass_mode`

**Title:** Bypass Mode

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |
| **Default**  | `"pull_request"`   |

**Description:** What onboarding writes for the admin bypass: `pull_request` (the same on every repo) or `always` (a per-repo opt-in). Default: pull_request.

Must be one of:
* "pull_request"
* "always"

#### <a name="push_profile_ci"></a>6.7.3. Property `Root > push > profile > ci`

**Title:** Ci

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |
| **Default**  | `"require-inert"`  |

**Description:** `require-inert`: workflows reachable from the namespace must hold no secrets; `accepted`: they may run with secrets. Default: require-inert.

Must be one of:
* "require-inert"
* "accepted"

#### <a name="push_profile_namespace"></a>6.7.4. Property `Root > push > profile > namespace`

**Title:** Namespace

|              |           |
| ------------ | --------- |
| **Type**     | `string`  |
| **Required** | No        |
| **Default**  | `"ta/**"` |

**Description:** The only branch prefix the bot may write, written `dir/**`. Never a bare `*` or `**`. Default: `ta/**`.

## <a name="read"></a>7. Property `Root > read`

**Title:** Read

|                           |              |
| ------------------------- | ------------ |
| **Type**                  | `object`     |
| **Required**              | No           |
| **Additional properties** | Not allowed  |
| **Defined in**            | #/$defs/Read |

**Description:** Read access for repos that have no file, and the standing deny list.

| Property                      | Pattern | Type    | Deprecated | Definition       | Title/Description |
| ----------------------------- | ------- | ------- | ---------- | ---------------- | ----------------- |
| - [adhoc](#read_adhoc )       | No      | object  | No         | In #/$defs/AdHoc | AdHoc             |
| - [implied](#read_implied )   | No      | boolean | No         | -                | Implied           |
| - [standing](#read_standing ) | No      | object  | No         | In #/$defs/Rule  | Rule              |

### <a name="read_adhoc"></a>7.1. Property `Root > read > adhoc`

**Title:** AdHoc

|                           |               |
| ------------------------- | ------------- |
| **Type**                  | `object`      |
| **Required**              | No            |
| **Additional properties** | Not allowed   |
| **Defined in**            | #/$defs/AdHoc |

**Description:** Repos readable by a time-limited grant.

| Property                          | Pattern | Type            | Deprecated | Definition | Title/Description |
| --------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [allow](#read_adhoc_allow )     | No      | array of string | No         | -          | Allow             |
| - [max_ttl](#read_adhoc_max_ttl ) | No      | string          | No         | -          | Max Ttl           |

#### <a name="read_adhoc_allow"></a>7.1.1. Property `Root > read > adhoc > allow`

**Title:** Allow

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Patterns of repos that may be granted ad hoc read. Default: none, so every ad hoc request is refused.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [allow items](#read_adhoc_allow_items) | -           |

##### <a name="read_adhoc_allow_items"></a>7.1.1.1. Root > read > adhoc > allow > allow items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="read_adhoc_max_ttl"></a>7.1.2. Property `Root > read > adhoc > max_ttl`

**Title:** Max Ttl

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |
| **Default**  | `"8h"`   |

**Description:** Longest ad hoc grant, as a number plus s, m or h (for example `30m`). A longer request is capped to this. Default: 8h.

### <a name="read_implied"></a>7.2. Property `Root > read > implied`

**Title:** Implied

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** When true, every repo the Reader App is installed on is standing-readable, minus deny patterns and critical repos. Default: false.

### <a name="read_standing"></a>7.3. Property `Root > read > standing`

**Title:** Rule

|                           |              |
| ------------------------- | ------------ |
| **Type**                  | `object`     |
| **Required**              | No           |
| **Additional properties** | Not allowed  |
| **Defined in**            | #/$defs/Rule |

**Description:** Repos readable at all times. Default: none.

| Property                         | Pattern | Type            | Deprecated | Definition | Title/Description |
| -------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [allow](#read_standing_allow ) | No      | array of string | No         | -          | Allow             |
| - [deny](#read_standing_deny )   | No      | array of string | No         | -          | Deny              |

#### <a name="read_standing_allow"></a>7.3.1. Property `Root > read > standing > allow`

**Title:** Allow

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Patterns a repo must match to be allowed. Default: none, so nothing is allowed.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be           | Description |
| ----------------------------------------- | ----------- |
| [allow items](#read_standing_allow_items) | -           |

##### <a name="read_standing_allow_items"></a>7.3.1.1. Root > read > standing > allow > allow items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="read_standing_deny"></a>7.3.2. Property `Root > read > standing > deny`

**Title:** Deny

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Patterns that refuse a repo even when an allow pattern matches. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be         | Description |
| --------------------------------------- | ----------- |
| [deny items](#read_standing_deny_items) | -           |

##### <a name="read_standing_deny_items"></a>7.3.2.1. Root > read > standing > deny > deny items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

## <a name="schema"></a>8. Property `Root > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this file. Required; an unknown version is refused.

Specific value: `1`

----------------------------------------------------------------------------------------------------------------------------
