# GitBroker

- [1. Property `GitBroker > github_apps`](#github_apps)
  - [1.1. Property `GitBroker > github_apps > pusher`](#github_apps_pusher)
    - [1.1.1. Property `GitBroker > github_apps > pusher > client_id`](#github_apps_pusher_client_id)
    - [1.1.2. Property `GitBroker > github_apps > pusher > slug`](#github_apps_pusher_slug)
  - [1.2. Property `GitBroker > github_apps > reader`](#github_apps_reader)
- [2. Property `GitBroker > grants`](#grants)
  - [2.1. Property `GitBroker > grants > push`](#grants_push)
    - [2.1.1. Property `GitBroker > grants > push > allow_delete`](#grants_push_allow_delete)
    - [2.1.2. Property `GitBroker > grants > push > allow_force`](#grants_push_allow_force)
    - [2.1.3. Property `GitBroker > grants > push > allowed_refs`](#grants_push_allowed_refs)
      - [2.1.3.1. GitBroker > grants > push > allowed_refs > allowed_refs items](#grants_push_allowed_refs_items)
    - [2.1.4. Property `GitBroker > grants > push > ci_read`](#grants_push_ci_read)
    - [2.1.5. Property `GitBroker > grants > push > denied_refs`](#grants_push_denied_refs)
      - [2.1.5.1. GitBroker > grants > push > denied_refs > denied_refs items](#grants_push_denied_refs_items)
    - [2.1.6. Property `GitBroker > grants > push > enabled`](#grants_push_enabled)
    - [2.1.7. Property `GitBroker > grants > push > limits`](#grants_push_limits)
      - [2.1.7.1. Property `GitBroker > grants > push > limits > max_concurrent`](#grants_push_limits_max_concurrent)
      - [2.1.7.2. Property `GitBroker > grants > push > limits > per_day`](#grants_push_limits_per_day)
      - [2.1.7.3. Property `GitBroker > grants > push > limits > per_repo_per_day`](#grants_push_limits_per_repo_per_day)
    - [2.1.8. Property `GitBroker > grants > push > paths`](#grants_push_paths)
      - [2.1.8.1. Property `GitBroker > grants > push > paths > anyOf > item 0`](#grants_push_paths_anyOf_i0)
        - [2.1.8.1.1. GitBroker > grants > push > paths > anyOf > item 0 > item 0 items](#grants_push_paths_anyOf_i0_items)
      - [2.1.8.2. Property `GitBroker > grants > push > paths > anyOf > item 1`](#grants_push_paths_anyOf_i1)
  - [2.2. Property `GitBroker > grants > read`](#grants_read)
    - [2.2.1. Property `GitBroker > grants > read > enabled`](#grants_read_enabled)
    - [2.2.2. Property `GitBroker > grants > read > ttl`](#grants_read_ttl)
- [3. Property `GitBroker > kind`](#kind)
- [4. Property `GitBroker > metadata`](#metadata)
  - [4.1. Property `GitBroker > metadata > annotations`](#metadata_annotations)
    - [4.1.1. Property `GitBroker > metadata > annotations > additionalProperties`](#metadata_annotations_additionalProperties)
  - [4.2. Property `GitBroker > metadata > labels`](#metadata_labels)
    - [4.2.1. GitBroker > metadata > labels > labels items](#metadata_labels_items)
  - [4.3. Property `GitBroker > metadata > name`](#metadata_name)
- [5. Property `GitBroker > notify`](#notify)
  - [5.1. Property `GitBroker > notify > channel`](#notify_channel)
    - [5.1.1. Property `GitBroker > notify > channel > anyOf > item 0`](#notify_channel_anyOf_i0)
    - [5.1.2. Property `GitBroker > notify > channel > anyOf > item 1`](#notify_channel_anyOf_i1)
  - [5.2. Property `GitBroker > notify > events`](#notify_events)
    - [5.2.1. GitBroker > notify > events > NotifyEvent](#notify_events_items)
- [6. Property `GitBroker > schema`](#schema)

**Title:** GitBroker

|                           |             |
| ------------------------- | ----------- |
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** A file under `policy/brokers/`: the git family's policy root, the GitHub Apps and the defaults every member inherits. It names no repo.

| Property                       | Pattern | Type   | Deprecated | Definition          | Title/Description |
| ------------------------------ | ------- | ------ | ---------- | ------------------- | ----------------- |
| - [github_apps](#github_apps ) | No      | object | No         | In #/$defs/Apps     | Apps              |
| + [grants](#grants )           | No      | object | No         | In #/$defs/Grants   | Grants            |
| + [kind](#kind )               | No      | const  | No         | -                   | Kind              |
| + [metadata](#metadata )       | No      | object | No         | In #/$defs/Metadata | Metadata          |
| + [notify](#notify )           | No      | object | No         | In #/$defs/Notify   | Notify            |
| + [schema](#schema )           | No      | const  | No         | -                   | Schema            |

## <a name="github_apps"></a>1. Property `GitBroker > github_apps`

**Title:** Apps

|                           |              |
| ------------------------- | ------------ |
| **Type**                  | `object`     |
| **Required**              | No           |
| **Additional properties** | Not allowed  |
| **Defined in**            | #/$defs/Apps |

**Description:** The GitHub Apps' public identifiers (keys stay in the deployment). Default: both empty.

| Property                         | Pattern | Type   | Deprecated | Definition                             | Title/Description |
| -------------------------------- | ------- | ------ | ---------- | -------------------------------------- | ----------------- |
| - [pusher](#github_apps_pusher ) | No      | object | No         | In #/$defs/AppRef                      | AppRef            |
| - [reader](#github_apps_reader ) | No      | object | No         | Same as [pusher](#github_apps_pusher ) | AppRef            |

### <a name="github_apps_pusher"></a>1.1. Property `GitBroker > github_apps > pusher`

**Title:** AppRef

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | No             |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/AppRef |

**Description:** The App whose key the git gate uses to push, open pull requests and look at repos. Default: off.

| Property                                      | Pattern | Type   | Deprecated | Definition | Title/Description |
| --------------------------------------------- | ------- | ------ | ---------- | ---------- | ----------------- |
| - [client_id](#github_apps_pusher_client_id ) | No      | string | No         | -          | Client Id         |
| - [slug](#github_apps_pusher_slug )           | No      | string | No         | -          | Slug              |

#### <a name="github_apps_pusher_client_id"></a>1.1.1. Property `GitBroker > github_apps > pusher > client_id`

**Title:** Client Id

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |
| **Default**  | `""`     |

**Description:** The App's public client id. Default: empty (the App is off).

#### <a name="github_apps_pusher_slug"></a>1.1.2. Property `GitBroker > github_apps > pusher > slug`

**Title:** Slug

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |
| **Default**  | `""`     |

**Description:** The App's URL name; onboarding finds its installation by it. Default: empty.

### <a name="github_apps_reader"></a>1.2. Property `GitBroker > github_apps > reader`

**Title:** AppRef

|                           |                               |
| ------------------------- | ----------------------------- |
| **Type**                  | `object`                      |
| **Required**              | No                            |
| **Additional properties** | Not allowed                   |
| **Same definition as**    | [pusher](#github_apps_pusher) |

**Description:** The read-only App that mints members' read tokens. Default: off.

## <a name="grants"></a>2. Property `GitBroker > grants`

**Title:** Grants

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | Yes            |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/Grants |

**Description:** The defaults every member's grants start from; a GitRepo document overrides them key by key. Required: nothing is implied.

| Property                | Pattern | Type   | Deprecated | Definition           | Title/Description |
| ----------------------- | ------- | ------ | ---------- | -------------------- | ----------------- |
| + [push](#grants_push ) | No      | object | No         | In #/$defs/PushGrant | PushGrant         |
| + [read](#grants_read ) | No      | object | No         | In #/$defs/ReadGrant | ReadGrant         |

### <a name="grants_push"></a>2.1. Property `GitBroker > grants > push`

**Title:** PushGrant

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | Yes               |
| **Additional properties** | Not allowed       |
| **Defined in**            | #/$defs/PushGrant |

**Description:** Push access through the git gate. Required at the root.

| Property                                     | Pattern | Type            | Deprecated | Definition            | Title/Description |
| -------------------------------------------- | ------- | --------------- | ---------- | --------------------- | ----------------- |
| + [allow_delete](#grants_push_allow_delete ) | No      | boolean         | No         | -                     | Allow Delete      |
| + [allow_force](#grants_push_allow_force )   | No      | boolean         | No         | -                     | Allow Force       |
| + [allowed_refs](#grants_push_allowed_refs ) | No      | array of string | No         | -                     | Allowed Refs      |
| + [ci_read](#grants_push_ci_read )           | No      | boolean         | No         | -                     | Ci Read           |
| + [denied_refs](#grants_push_denied_refs )   | No      | array of string | No         | -                     | Denied Refs       |
| + [enabled](#grants_push_enabled )           | No      | boolean         | No         | -                     | Enabled           |
| + [limits](#grants_push_limits )             | No      | object          | No         | In #/$defs/PushLimits | PushLimits        |
| - [paths](#grants_push_paths )               | No      | Combination     | No         | -                     | Paths             |

#### <a name="grants_push_allow_delete"></a>2.1.1. Property `GitBroker > grants > push > allow_delete`

**Title:** Allow Delete

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether a non-default ref may be deleted. The default branch is never deleted. Required at the root.

#### <a name="grants_push_allow_force"></a>2.1.2. Property `GitBroker > grants > push > allow_force`

**Title:** Allow Force

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether a non-default ref may be force-pushed. The default branch is always fast-forward only. Required at the root.

#### <a name="grants_push_allowed_refs"></a>2.1.3. Property `GitBroker > grants > push > allowed_refs`

**Title:** Allowed Refs

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** Branches the gate lets agents create and update: exact names (`main`), `dir/**` prefixes (`ta/**`), or `$default` (the live default branch). Never a tag, a bare `*` or a mid-name wildcard [ref-grammar]. The default branch opens only through an exact entry or `$default`, and only with `paths`. Required at the root.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                       | Description |
| ----------------------------------------------------- | ----------- |
| [allowed_refs items](#grants_push_allowed_refs_items) | -           |

##### <a name="grants_push_allowed_refs_items"></a>2.1.3.1. GitBroker > grants > push > allowed_refs > allowed_refs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="grants_push_ci_read"></a>2.1.4. Property `GitBroker > grants > push > ci_read`

**Title:** Ci Read

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether the read tokens for this member also read checks, Actions runs and statuses (the Reader App must have those permissions). Required at the root.

#### <a name="grants_push_denied_refs"></a>2.1.5. Property `GitBroker > grants > push > denied_refs`

**Title:** Denied Refs

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | Yes               |

**Description:** Branches taken out of `allowed_refs`, same grammar; a ref is pushable when it matches `allowed_refs` and not `denied_refs`. The root default `[$default]` keeps agents off the default branch. Required at the root.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                     | Description |
| --------------------------------------------------- | ----------- |
| [denied_refs items](#grants_push_denied_refs_items) | -           |

##### <a name="grants_push_denied_refs_items"></a>2.1.5.1. GitBroker > grants > push > denied_refs > denied_refs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="grants_push_enabled"></a>2.1.6. Property `GitBroker > grants > push > enabled`

**Title:** Enabled

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether the gate accepts pushes for this member. Required at the root.

#### <a name="grants_push_limits"></a>2.1.7. Property `GitBroker > grants > push > limits`

**Title:** PushLimits

|                           |                    |
| ------------------------- | ------------------ |
| **Type**                  | `object`           |
| **Required**              | Yes                |
| **Additional properties** | Not allowed        |
| **Defined in**            | #/$defs/PushLimits |

**Description:** Rate limits on pushes. Required at the root.

| Property                                                    | Pattern | Type    | Deprecated | Definition | Title/Description |
| ----------------------------------------------------------- | ------- | ------- | ---------- | ---------- | ----------------- |
| + [max_concurrent](#grants_push_limits_max_concurrent )     | No      | integer | No         | -          | Max Concurrent    |
| + [per_day](#grants_push_limits_per_day )                   | No      | integer | No         | -          | Per Day           |
| + [per_repo_per_day](#grants_push_limits_per_repo_per_day ) | No      | integer | No         | -          | Per Repo Per Day  |

##### <a name="grants_push_limits_max_concurrent"></a>2.1.7.1. Property `GitBroker > grants > push > limits > max_concurrent`

**Title:** Max Concurrent

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | Yes       |

**Description:** Pushes the gate processes at once. Root only. Required.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

##### <a name="grants_push_limits_per_day"></a>2.1.7.2. Property `GitBroker > grants > push > limits > per_day`

**Title:** Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | Yes       |

**Description:** Pushes the gate accepts across all repos in a rolling 24 hours. Root only. Required.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

##### <a name="grants_push_limits_per_repo_per_day"></a>2.1.7.3. Property `GitBroker > grants > push > limits > per_repo_per_day`

**Title:** Per Repo Per Day

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | Yes       |

**Description:** Pushes the gate accepts for one repo in a rolling 24 hours. Required at the root.

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

#### <a name="grants_push_paths"></a>2.1.8. Property `GitBroker > grants > push > paths`

**Title:** Paths

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Where a push may change files: exact files or `dir/` prefixes, checked on every commit the push adds, renames and mode changes counted. Applies to every allowed ref. Default: absent, the whole repo. Required (non-empty) when `allowed_refs` opens the default branch [default-needs-paths]. An empty list is refused [paths-empty].

| Any of(Option)                        |
| ------------------------------------- |
| [item 0](#grants_push_paths_anyOf_i0) |
| [item 1](#grants_push_paths_anyOf_i1) |

##### <a name="grants_push_paths_anyOf_i0"></a>2.1.8.1. Property `GitBroker > grants > push > paths > anyOf > item 0`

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

| Each item of this array must be                   | Description |
| ------------------------------------------------- | ----------- |
| [item 0 items](#grants_push_paths_anyOf_i0_items) | -           |

###### <a name="grants_push_paths_anyOf_i0_items"></a>2.1.8.1.1. GitBroker > grants > push > paths > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="grants_push_paths_anyOf_i1"></a>2.1.8.2. Property `GitBroker > grants > push > paths > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="grants_read"></a>2.2. Property `GitBroker > grants > read`

**Title:** ReadGrant

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | Yes               |
| **Additional properties** | Not allowed       |
| **Defined in**            | #/$defs/ReadGrant |

**Description:** Read access. Required at the root.

| Property                           | Pattern | Type    | Deprecated | Definition | Title/Description |
| ---------------------------------- | ------- | ------- | ---------- | ---------- | ----------------- |
| + [enabled](#grants_read_enabled ) | No      | boolean | No         | -          | Enabled           |
| + [ttl](#grants_read_ttl )         | No      | string  | No         | -          | Ttl               |

#### <a name="grants_read_enabled"></a>2.2.1. Property `GitBroker > grants > read > enabled`

**Title:** Enabled

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | Yes       |

**Description:** Whether the sandbox may read this member: when git asks, the broker mints a one-repo read token. A repo that is not a member is never served. Required at the root.

#### <a name="grants_read_ttl"></a>2.2.2. Property `GitBroker > grants > read > ttl`

**Title:** Ttl

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** How long the read credential the broker hands out lives, as a number plus s, m or h (`30m`). A request cannot ask for another; GitHub's own 1 hour limit on installation tokens caps anything longer. Required at the root.

## <a name="kind"></a>3. Property `GitBroker > kind`

**Title:** Kind

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** The resource type. Required.

Specific value: `"GitBroker"`

## <a name="metadata"></a>4. Property `GitBroker > metadata`

**Title:** Metadata

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | Yes              |
| **Additional properties** | Not allowed      |
| **Defined in**            | #/$defs/Metadata |

**Description:** The document's name, labels and annotations. Required.

| Property                                | Pattern | Type            | Deprecated | Definition | Title/Description |
| --------------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [annotations](#metadata_annotations ) | No      | object          | No         | -          | Annotations       |
| - [labels](#metadata_labels )           | No      | array of string | No         | -          | Labels            |
| + [name](#metadata_name )               | No      | string          | No         | -          | Name              |

### <a name="metadata_annotations"></a>4.1. Property `GitBroker > metadata > annotations`

**Title:** Annotations

|                           |                                                                                                   |
| ------------------------- | ------------------------------------------------------------------------------------------------- |
| **Type**                  | `object`                                                                                          |
| **Required**              | No                                                                                                |
| **Additional properties** | [Each additional property must conform to the schema](#metadata_annotations_additionalProperties) |

**Description:** Ad hoc notes for tools and people (a tool's record, an owner, a link): never selected on and never decisive, so no enforcement code reads them. Keys are lowercase with an optional namespace (`onboard.ta/verified-at`), at most 63 characters; values at most 1 KiB; 8 KiB per document; a value that looks like a credential is refused because the policy repo is public. Default: none.

| Property                                          | Pattern | Type   | Deprecated | Definition | Title/Description |
| ------------------------------------------------- | ------- | ------ | ---------- | ---------- | ----------------- |
| - [](#metadata_annotations_additionalProperties ) | No      | string | No         | -          | -                 |

#### <a name="metadata_annotations_additionalProperties"></a>4.1.1. Property `GitBroker > metadata > annotations > additionalProperties`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="metadata_labels"></a>4.2. Property `GitBroker > metadata > labels`

**Title:** Labels

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Free tags, and the only thing a selector reads (lowercase letters, digits, `.`, `_`, `-`). The broker and gate give them no meaning. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [labels items](#metadata_labels_items) | -           |

#### <a name="metadata_labels_items"></a>4.2.1. GitBroker > metadata > labels > labels items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="metadata_name"></a>4.3. Property `GitBroker > metadata > name`

**Title:** Name

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | Yes      |

**Description:** The unique identifier other documents reference this one by: lowercase letters, digits, `.`, `_` and `-`, at most 63 characters, unique among documents of the same kind. Required.

## <a name="notify"></a>5. Property `GitBroker > notify`

**Title:** Notify

|                           |                |
| ------------------------- | -------------- |
| **Type**                  | `object`       |
| **Required**              | Yes            |
| **Additional properties** | Not allowed    |
| **Defined in**            | #/$defs/Notify |

**Description:** The default notification settings every member starts from. Required.

| Property                      | Pattern | Type        | Deprecated | Definition | Title/Description |
| ----------------------------- | ------- | ----------- | ---------- | ---------- | ----------------- |
| - [channel](#notify_channel ) | No      | Combination | No         | -          | Channel           |
| + [events](#notify_events )   | No      | array       | No         | -          | Events            |

### <a name="notify_channel"></a>5.1. Property `GitBroker > notify > channel`

**Title:** Channel

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** The chat channel for this repo's notices. Default: none, which is the controller's default channel.

| Any of(Option)                     |
| ---------------------------------- |
| [item 0](#notify_channel_anyOf_i0) |
| [item 1](#notify_channel_anyOf_i1) |

#### <a name="notify_channel_anyOf_i0"></a>5.1.1. Property `GitBroker > notify > channel > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

| Restrictions                      |                                                                                                                   |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[a-z0-9][a-z0-9_-]{0,63}$``` [Test](https://regex101.com/?regex=%5E%5Ba-z0-9%5D%5Ba-z0-9_-%5D%7B0%2C63%7D%24) |

#### <a name="notify_channel_anyOf_i1"></a>5.1.2. Property `GitBroker > notify > channel > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="notify_events"></a>5.2. Property `GitBroker > notify > events`

**Title:** Events

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** The events that post a notice: `pr_open` (a pull request is ready for review), `pr_merged` (the outcome of a pull request a CI merger handles), `pr_stalled` (a watched pull request had no outcome in the watch window). A list replaces the inherited one; `[]` is silence. Required at the root.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be     | Description                                   |
| ----------------------------------- | --------------------------------------------- |
| [NotifyEvent](#notify_events_items) | The pull-request events a repo can notify on. |

#### <a name="notify_events_items"></a>5.2.1. GitBroker > notify > events > NotifyEvent

**Title:** NotifyEvent

|                |                     |
| -------------- | ------------------- |
| **Type**       | `enum (of string)`  |
| **Required**   | No                  |
| **Defined in** | #/$defs/NotifyEvent |

**Description:** The pull-request events a repo can notify on.

Must be one of:
* "pr_open"
* "pr_merged"
* "pr_stalled"

## <a name="schema"></a>6. Property `GitBroker > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this document. Required; an unknown version is refused.

Specific value: `1`

----------------------------------------------------------------------------------------------------------------------------
