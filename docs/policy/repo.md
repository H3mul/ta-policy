# Schema Docs

- [1. Property `root > oneOf > GateRepo`](#oneOf_i0)
  - [1.1. Property `root > oneOf > GateRepo > delete`](#oneOf_i0_delete)
    - [1.1.1. Property `root > oneOf > GateRepo > delete > anyOf > item 0`](#oneOf_i0_delete_anyOf_i0)
    - [1.1.2. Property `root > oneOf > GateRepo > delete > anyOf > item 1`](#oneOf_i0_delete_anyOf_i1)
  - [1.2. Property `root > oneOf > GateRepo > force`](#oneOf_i0_force)
    - [1.2.1. Property `root > oneOf > GateRepo > force > anyOf > item 0`](#oneOf_i0_force_anyOf_i0)
    - [1.2.2. Property `root > oneOf > GateRepo > force > anyOf > item 1`](#oneOf_i0_force_anyOf_i1)
  - [1.3. Property `root > oneOf > GateRepo > labels`](#oneOf_i0_labels)
    - [1.3.1. root > oneOf > GateRepo > labels > labels items](#oneOf_i0_labels_items)
  - [1.4. Property `root > oneOf > GateRepo > paths`](#oneOf_i0_paths)
    - [1.4.1. Property `root > oneOf > GateRepo > paths > anyOf > item 0`](#oneOf_i0_paths_anyOf_i0)
      - [1.4.1.1. root > oneOf > GateRepo > paths > anyOf > item 0 > item 0 items](#oneOf_i0_paths_anyOf_i0_items)
    - [1.4.2. Property `root > oneOf > GateRepo > paths > anyOf > item 1`](#oneOf_i0_paths_anyOf_i1)
  - [1.5. Property `root > oneOf > GateRepo > project`](#oneOf_i0_project)
    - [1.5.1. Property `root > oneOf > GateRepo > project > anyOf > item 0`](#oneOf_i0_project_anyOf_i0)
    - [1.5.2. Property `root > oneOf > GateRepo > project > anyOf > item 1`](#oneOf_i0_project_anyOf_i1)
  - [1.6. Property `root > oneOf > GateRepo > protected`](#oneOf_i0_protected)
    - [1.6.1. Property `root > oneOf > GateRepo > protected > anyOf > item 0`](#oneOf_i0_protected_anyOf_i0)
      - [1.6.1.1. root > oneOf > GateRepo > protected > anyOf > item 0 > item 0 items](#oneOf_i0_protected_anyOf_i0_items)
    - [1.6.2. Property `root > oneOf > GateRepo > protected > anyOf > item 1`](#oneOf_i0_protected_anyOf_i1)
  - [1.7. Property `root > oneOf > GateRepo > refs`](#oneOf_i0_refs)
    - [1.7.1. Property `root > oneOf > GateRepo > refs > anyOf > item 0`](#oneOf_i0_refs_anyOf_i0)
      - [1.7.1.1. root > oneOf > GateRepo > refs > anyOf > item 0 > item 0 items](#oneOf_i0_refs_anyOf_i0_items)
    - [1.7.2. Property `root > oneOf > GateRepo > refs > anyOf > item 1`](#oneOf_i0_refs_anyOf_i1)
  - [1.8. Property `root > oneOf > GateRepo > repo`](#oneOf_i0_repo)
    - [1.8.1. Property `root > oneOf > GateRepo > repo > anyOf > item 0`](#oneOf_i0_repo_anyOf_i0)
    - [1.8.2. Property `root > oneOf > GateRepo > repo > anyOf > item 1`](#oneOf_i0_repo_anyOf_i1)
  - [1.9. Property `root > oneOf > GateRepo > schema`](#oneOf_i0_schema)
  - [1.10. Property `root > oneOf > GateRepo > standing`](#oneOf_i0_standing)
    - [1.10.1. Property `root > oneOf > GateRepo > standing > anyOf > item 0`](#oneOf_i0_standing_anyOf_i0)
    - [1.10.2. Property `root > oneOf > GateRepo > standing > anyOf > item 1`](#oneOf_i0_standing_anyOf_i1)
  - [1.11. Property `root > oneOf > GateRepo > tier`](#oneOf_i0_tier)
- [2. Property `root > oneOf > StandardRepo`](#oneOf_i1)
  - [2.1. Property `root > oneOf > StandardRepo > accept_ci`](#oneOf_i1_accept_ci)
  - [2.2. Property `root > oneOf > StandardRepo > ci_read`](#oneOf_i1_ci_read)
    - [2.2.1. Property `root > oneOf > StandardRepo > ci_read > anyOf > item 0`](#oneOf_i1_ci_read_anyOf_i0)
    - [2.2.2. Property `root > oneOf > StandardRepo > ci_read > anyOf > item 1`](#oneOf_i1_ci_read_anyOf_i1)
  - [2.3. Property `root > oneOf > StandardRepo > labels`](#oneOf_i1_labels)
    - [2.3.1. root > oneOf > StandardRepo > labels > labels items](#oneOf_i1_labels_items)
  - [2.4. Property `root > oneOf > StandardRepo > per_repo_per_day`](#oneOf_i1_per_repo_per_day)
    - [2.4.1. Property `root > oneOf > StandardRepo > per_repo_per_day > anyOf > item 0`](#oneOf_i1_per_repo_per_day_anyOf_i0)
    - [2.4.2. Property `root > oneOf > StandardRepo > per_repo_per_day > anyOf > item 1`](#oneOf_i1_per_repo_per_day_anyOf_i1)
  - [2.5. Property `root > oneOf > StandardRepo > project`](#oneOf_i1_project)
    - [2.5.1. Property `root > oneOf > StandardRepo > project > anyOf > item 0`](#oneOf_i1_project_anyOf_i0)
    - [2.5.2. Property `root > oneOf > StandardRepo > project > anyOf > item 1`](#oneOf_i1_project_anyOf_i1)
  - [2.6. Property `root > oneOf > StandardRepo > repo`](#oneOf_i1_repo)
    - [2.6.1. Property `root > oneOf > StandardRepo > repo > anyOf > item 0`](#oneOf_i1_repo_anyOf_i0)
    - [2.6.2. Property `root > oneOf > StandardRepo > repo > anyOf > item 1`](#oneOf_i1_repo_anyOf_i1)
  - [2.7. Property `root > oneOf > StandardRepo > schema`](#oneOf_i1_schema)
  - [2.8. Property `root > oneOf > StandardRepo > standing`](#oneOf_i1_standing)
    - [2.8.1. Property `root > oneOf > StandardRepo > standing > anyOf > item 0`](#oneOf_i1_standing_anyOf_i0)
    - [2.8.2. Property `root > oneOf > StandardRepo > standing > anyOf > item 1`](#oneOf_i1_standing_anyOf_i1)
  - [2.9. Property `root > oneOf > StandardRepo > tier`](#oneOf_i1_tier)
- [3. Property `root > oneOf > CriticalRepo`](#oneOf_i2)
  - [3.1. Property `root > oneOf > CriticalRepo > ci_read`](#oneOf_i2_ci_read)
    - [3.1.1. Property `root > oneOf > CriticalRepo > ci_read > anyOf > item 0`](#oneOf_i2_ci_read_anyOf_i0)
    - [3.1.2. Property `root > oneOf > CriticalRepo > ci_read > anyOf > item 1`](#oneOf_i2_ci_read_anyOf_i1)
  - [3.2. Property `root > oneOf > CriticalRepo > hardening`](#oneOf_i2_hardening)
    - [3.2.1. Property `root > oneOf > CriticalRepo > hardening > actions`](#oneOf_i2_hardening_actions)
      - [3.2.1.1. Property `root > oneOf > CriticalRepo > hardening > actions > anyOf > item 0`](#oneOf_i2_hardening_actions_anyOf_i0)
      - [3.2.1.2. Property `root > oneOf > CriticalRepo > hardening > actions > anyOf > item 1`](#oneOf_i2_hardening_actions_anyOf_i1)
    - [3.2.2. Property `root > oneOf > CriticalRepo > hardening > admin`](#oneOf_i2_hardening_admin)
      - [3.2.2.1. Property `root > oneOf > CriticalRepo > hardening > admin > anyOf > item 0`](#oneOf_i2_hardening_admin_anyOf_i0)
      - [3.2.2.2. Property `root > oneOf > CriticalRepo > hardening > admin > anyOf > item 1`](#oneOf_i2_hardening_admin_anyOf_i1)
    - [3.2.3. Property `root > oneOf > CriticalRepo > hardening > admin_bypass`](#oneOf_i2_hardening_admin_bypass)
      - [3.2.3.1. Property `root > oneOf > CriticalRepo > hardening > admin_bypass > anyOf > item 0`](#oneOf_i2_hardening_admin_bypass_anyOf_i0)
      - [3.2.3.2. Property `root > oneOf > CriticalRepo > hardening > admin_bypass > anyOf > item 1`](#oneOf_i2_hardening_admin_bypass_anyOf_i1)
    - [3.2.4. Property `root > oneOf > CriticalRepo > hardening > allowed_actions`](#oneOf_i2_hardening_allowed_actions)
      - [3.2.4.1. Property `root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 0`](#oneOf_i2_hardening_allowed_actions_anyOf_i0)
        - [3.2.4.1.1. root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 0 > item 0 items](#oneOf_i2_hardening_allowed_actions_anyOf_i0_items)
      - [3.2.4.2. Property `root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 1`](#oneOf_i2_hardening_allowed_actions_anyOf_i1)
    - [3.2.5. Property `root > oneOf > CriticalRepo > hardening > checks`](#oneOf_i2_hardening_checks)
      - [3.2.5.1. Property `root > oneOf > CriticalRepo > hardening > checks > anyOf > item 0`](#oneOf_i2_hardening_checks_anyOf_i0)
        - [3.2.5.1.1. root > oneOf > CriticalRepo > hardening > checks > anyOf > item 0 > item 0 items](#oneOf_i2_hardening_checks_anyOf_i0_items)
      - [3.2.5.2. Property `root > oneOf > CriticalRepo > hardening > checks > anyOf > item 1`](#oneOf_i2_hardening_checks_anyOf_i1)
    - [3.2.6. Property `root > oneOf > CriticalRepo > hardening > collaborators`](#oneOf_i2_hardening_collaborators)
      - [3.2.6.1. Property `root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 0`](#oneOf_i2_hardening_collaborators_anyOf_i0)
        - [3.2.6.1.1. root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 0 > item 0 items](#oneOf_i2_hardening_collaborators_anyOf_i0_items)
      - [3.2.6.2. Property `root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 1`](#oneOf_i2_hardening_collaborators_anyOf_i1)
    - [3.2.7. Property `root > oneOf > CriticalRepo > hardening > environments`](#oneOf_i2_hardening_environments)
      - [3.2.7.1. Property `root > oneOf > CriticalRepo > hardening > environments > anyOf > item 0`](#oneOf_i2_hardening_environments_anyOf_i0)
        - [3.2.7.1.1. root > oneOf > CriticalRepo > hardening > environments > anyOf > item 0 > item 0 items](#oneOf_i2_hardening_environments_anyOf_i0_items)
      - [3.2.7.2. Property `root > oneOf > CriticalRepo > hardening > environments > anyOf > item 1`](#oneOf_i2_hardening_environments_anyOf_i1)
    - [3.2.8. Property `root > oneOf > CriticalRepo > hardening > interaction`](#oneOf_i2_hardening_interaction)
      - [3.2.8.1. Property `root > oneOf > CriticalRepo > hardening > interaction > anyOf > item 0`](#oneOf_i2_hardening_interaction_anyOf_i0)
      - [3.2.8.2. Property `root > oneOf > CriticalRepo > hardening > interaction > anyOf > item 1`](#oneOf_i2_hardening_interaction_anyOf_i1)
    - [3.2.9. Property `root > oneOf > CriticalRepo > hardening > min_approvals`](#oneOf_i2_hardening_min_approvals)
      - [3.2.9.1. Property `root > oneOf > CriticalRepo > hardening > min_approvals > anyOf > item 0`](#oneOf_i2_hardening_min_approvals_anyOf_i0)
      - [3.2.9.2. Property `root > oneOf > CriticalRepo > hardening > min_approvals > anyOf > item 1`](#oneOf_i2_hardening_min_approvals_anyOf_i1)
    - [3.2.10. Property `root > oneOf > CriticalRepo > hardening > owners`](#oneOf_i2_hardening_owners)
      - [3.2.10.1. Property `root > oneOf > CriticalRepo > hardening > owners > anyOf > item 0`](#oneOf_i2_hardening_owners_anyOf_i0)
        - [3.2.10.1.1. root > oneOf > CriticalRepo > hardening > owners > anyOf > item 0 > item 0 items](#oneOf_i2_hardening_owners_anyOf_i0_items)
      - [3.2.10.2. Property `root > oneOf > CriticalRepo > hardening > owners > anyOf > item 1`](#oneOf_i2_hardening_owners_anyOf_i1)
    - [3.2.11. Property `root > oneOf > CriticalRepo > hardening > pin_actions`](#oneOf_i2_hardening_pin_actions)
      - [3.2.11.1. Property `root > oneOf > CriticalRepo > hardening > pin_actions > anyOf > item 0`](#oneOf_i2_hardening_pin_actions_anyOf_i0)
      - [3.2.11.2. Property `root > oneOf > CriticalRepo > hardening > pin_actions > anyOf > item 1`](#oneOf_i2_hardening_pin_actions_anyOf_i1)
    - [3.2.12. Property `root > oneOf > CriticalRepo > hardening > protect_tags`](#oneOf_i2_hardening_protect_tags)
      - [3.2.12.1. Property `root > oneOf > CriticalRepo > hardening > protect_tags > anyOf > item 0`](#oneOf_i2_hardening_protect_tags_anyOf_i0)
      - [3.2.12.2. Property `root > oneOf > CriticalRepo > hardening > protect_tags > anyOf > item 1`](#oneOf_i2_hardening_protect_tags_anyOf_i1)
    - [3.2.13. Property `root > oneOf > CriticalRepo > hardening > visibility`](#oneOf_i2_hardening_visibility)
      - [3.2.13.1. Property `root > oneOf > CriticalRepo > hardening > visibility > anyOf > item 0`](#oneOf_i2_hardening_visibility_anyOf_i0)
      - [3.2.13.2. Property `root > oneOf > CriticalRepo > hardening > visibility > anyOf > item 1`](#oneOf_i2_hardening_visibility_anyOf_i1)
  - [3.3. Property `root > oneOf > CriticalRepo > labels`](#oneOf_i2_labels)
    - [3.3.1. root > oneOf > CriticalRepo > labels > labels items](#oneOf_i2_labels_items)
  - [3.4. Property `root > oneOf > CriticalRepo > per_repo_per_day`](#oneOf_i2_per_repo_per_day)
    - [3.4.1. Property `root > oneOf > CriticalRepo > per_repo_per_day > anyOf > item 0`](#oneOf_i2_per_repo_per_day_anyOf_i0)
    - [3.4.2. Property `root > oneOf > CriticalRepo > per_repo_per_day > anyOf > item 1`](#oneOf_i2_per_repo_per_day_anyOf_i1)
  - [3.5. Property `root > oneOf > CriticalRepo > project`](#oneOf_i2_project)
    - [3.5.1. Property `root > oneOf > CriticalRepo > project > anyOf > item 0`](#oneOf_i2_project_anyOf_i0)
    - [3.5.2. Property `root > oneOf > CriticalRepo > project > anyOf > item 1`](#oneOf_i2_project_anyOf_i1)
  - [3.6. Property `root > oneOf > CriticalRepo > repo`](#oneOf_i2_repo)
    - [3.6.1. Property `root > oneOf > CriticalRepo > repo > anyOf > item 0`](#oneOf_i2_repo_anyOf_i0)
    - [3.6.2. Property `root > oneOf > CriticalRepo > repo > anyOf > item 1`](#oneOf_i2_repo_anyOf_i1)
  - [3.7. Property `root > oneOf > CriticalRepo > schema`](#oneOf_i2_schema)
  - [3.8. Property `root > oneOf > CriticalRepo > standing`](#oneOf_i2_standing)
    - [3.8.1. Property `root > oneOf > CriticalRepo > standing > anyOf > item 0`](#oneOf_i2_standing_anyOf_i0)
    - [3.8.2. Property `root > oneOf > CriticalRepo > standing > anyOf > item 1`](#oneOf_i2_standing_anyOf_i1)
  - [3.9. Property `root > oneOf > CriticalRepo > static_workflows`](#oneOf_i2_static_workflows)
    - [3.9.1. root > oneOf > CriticalRepo > static_workflows > static_workflows items](#oneOf_i2_static_workflows_items)
  - [3.10. Property `root > oneOf > CriticalRepo > tier`](#oneOf_i2_tier)
- [4. Property `root > oneOf > PolicyRepo`](#oneOf_i3)
  - [4.1. Property `root > oneOf > PolicyRepo > labels`](#oneOf_i3_labels)
    - [4.1.1. root > oneOf > PolicyRepo > labels > labels items](#oneOf_i3_labels_items)
  - [4.2. Property `root > oneOf > PolicyRepo > paths`](#oneOf_i3_paths)
    - [4.2.1. root > oneOf > PolicyRepo > paths > paths items](#oneOf_i3_paths_items)
  - [4.3. Property `root > oneOf > PolicyRepo > project`](#oneOf_i3_project)
    - [4.3.1. Property `root > oneOf > PolicyRepo > project > anyOf > item 0`](#oneOf_i3_project_anyOf_i0)
    - [4.3.2. Property `root > oneOf > PolicyRepo > project > anyOf > item 1`](#oneOf_i3_project_anyOf_i1)
  - [4.4. Property `root > oneOf > PolicyRepo > repo`](#oneOf_i3_repo)
    - [4.4.1. Property `root > oneOf > PolicyRepo > repo > anyOf > item 0`](#oneOf_i3_repo_anyOf_i0)
    - [4.4.2. Property `root > oneOf > PolicyRepo > repo > anyOf > item 1`](#oneOf_i3_repo_anyOf_i1)
  - [4.5. Property `root > oneOf > PolicyRepo > schema`](#oneOf_i3_schema)
  - [4.6. Property `root > oneOf > PolicyRepo > standing`](#oneOf_i3_standing)
    - [4.6.1. Property `root > oneOf > PolicyRepo > standing > anyOf > item 0`](#oneOf_i3_standing_anyOf_i0)
    - [4.6.2. Property `root > oneOf > PolicyRepo > standing > anyOf > item 1`](#oneOf_i3_standing_anyOf_i1)
  - [4.7. Property `root > oneOf > PolicyRepo > tier`](#oneOf_i3_tier)

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

| One of(Option)            |
| ------------------------- |
| [GateRepo](#oneOf_i0)     |
| [StandardRepo](#oneOf_i1) |
| [CriticalRepo](#oneOf_i2) |
| [PolicyRepo](#oneOf_i3)   |

## <a name="oneOf_i0"></a>1. Property `root > oneOf > GateRepo`

**Title:** GateRepo

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Not allowed      |
| **Defined in**            | #/$defs/GateRepo |

**Description:** A repo served by the git gate: no ruleset is needed, the gate enforces the policy.

| Property                            | Pattern | Type            | Deprecated | Definition | Title/Description |
| ----------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [delete](#oneOf_i0_delete )       | No      | Combination     | No         | -          | Delete            |
| - [force](#oneOf_i0_force )         | No      | Combination     | No         | -          | Force             |
| - [labels](#oneOf_i0_labels )       | No      | array of string | No         | -          | Labels            |
| - [paths](#oneOf_i0_paths )         | No      | Combination     | No         | -          | Paths             |
| - [project](#oneOf_i0_project )     | No      | Combination     | No         | -          | Project           |
| - [protected](#oneOf_i0_protected ) | No      | Combination     | No         | -          | Protected         |
| - [refs](#oneOf_i0_refs )           | No      | Combination     | No         | -          | Refs              |
| - [repo](#oneOf_i0_repo )           | No      | Combination     | No         | -          | Repo              |
| + [schema](#oneOf_i0_schema )       | No      | const           | No         | -          | Schema            |
| - [standing](#oneOf_i0_standing )   | No      | Combination     | No         | -          | Standing          |
| + [tier](#oneOf_i0_tier )           | No      | const           | No         | -          | Tier              |

### <a name="oneOf_i0_delete"></a>1.1. Property `root > oneOf > GateRepo > delete`

**Title:** Delete

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether a non-protected ref may be deleted. Default: inherit the root default.

| Any of(Option)                      |
| ----------------------------------- |
| [item 0](#oneOf_i0_delete_anyOf_i0) |
| [item 1](#oneOf_i0_delete_anyOf_i1) |

#### <a name="oneOf_i0_delete_anyOf_i0"></a>1.1.1. Property `root > oneOf > GateRepo > delete > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i0_delete_anyOf_i1"></a>1.1.2. Property `root > oneOf > GateRepo > delete > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_force"></a>1.2. Property `root > oneOf > GateRepo > force`

**Title:** Force

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether a non-protected ref may be force-pushed. Default: inherit the root default.

| Any of(Option)                     |
| ---------------------------------- |
| [item 0](#oneOf_i0_force_anyOf_i0) |
| [item 1](#oneOf_i0_force_anyOf_i1) |

#### <a name="oneOf_i0_force_anyOf_i0"></a>1.2.1. Property `root > oneOf > GateRepo > force > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i0_force_anyOf_i1"></a>1.2.2. Property `root > oneOf > GateRepo > force > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_labels"></a>1.3. Property `root > oneOf > GateRepo > labels`

**Title:** Labels

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Free tags that sweeps and nag vectors select on. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [labels items](#oneOf_i0_labels_items) | -           |

#### <a name="oneOf_i0_labels_items"></a>1.3.1. root > oneOf > GateRepo > labels > labels items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i0_paths"></a>1.4. Property `root > oneOf > GateRepo > paths`

**Title:** Paths

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Where a push may change files: exact files or `dir/` prefixes, checked on every commit the push adds, renames and mode changes counted. Applies to every ref in `refs`. Omitted: inherit the root default (itself omitted means the whole repo). Required when `refs` opens a protected branch. An empty list is refused [paths-empty].

| Any of(Option)                     |
| ---------------------------------- |
| [item 0](#oneOf_i0_paths_anyOf_i0) |
| [item 1](#oneOf_i0_paths_anyOf_i1) |

#### <a name="oneOf_i0_paths_anyOf_i0"></a>1.4.1. Property `root > oneOf > GateRepo > paths > anyOf > item 0`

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

| Each item of this array must be                | Description |
| ---------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i0_paths_anyOf_i0_items) | -           |

##### <a name="oneOf_i0_paths_anyOf_i0_items"></a>1.4.1.1. root > oneOf > GateRepo > paths > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i0_paths_anyOf_i1"></a>1.4.2. Property `root > oneOf > GateRepo > paths > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_project"></a>1.5. Property `root > oneOf > GateRepo > project`

**Title:** Project

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** The project this repo belongs to; a project's repo list is derived from these. Default: none.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i0_project_anyOf_i0) |
| [item 1](#oneOf_i0_project_anyOf_i1) |

#### <a name="oneOf_i0_project_anyOf_i0"></a>1.5.1. Property `root > oneOf > GateRepo > project > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i0_project_anyOf_i1"></a>1.5.2. Property `root > oneOf > GateRepo > project > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_protected"></a>1.6. Property `root > oneOf > GateRepo > protected`

**Title:** Protected

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Branches that `refs` globs never open: `$default` (the live default branch) and patterns such as `release/**`. Tags are always protected by the gate itself. A protected branch is fast-forward only and cannot be deleted, whatever `force` and `delete` say. Default: inherit the root default.

| Any of(Option)                         |
| -------------------------------------- |
| [item 0](#oneOf_i0_protected_anyOf_i0) |
| [item 1](#oneOf_i0_protected_anyOf_i1) |

#### <a name="oneOf_i0_protected_anyOf_i0"></a>1.6.1. Property `root > oneOf > GateRepo > protected > anyOf > item 0`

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

| Each item of this array must be                    | Description |
| -------------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i0_protected_anyOf_i0_items) | -           |

##### <a name="oneOf_i0_protected_anyOf_i0_items"></a>1.6.1.1. root > oneOf > GateRepo > protected > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i0_protected_anyOf_i1"></a>1.6.2. Property `root > oneOf > GateRepo > protected > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_refs"></a>1.7. Property `root > oneOf > GateRepo > refs`

**Title:** Refs

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Branches the gate lets agents create and update: exact names (`main`) or `dir/**` prefixes (`ta/**`). Never a tag, a bare `*` or a mid-name wildcard [ref-grammar]. A protected branch opens only through an exact entry here. Default: inherit the root default.

| Any of(Option)                    |
| --------------------------------- |
| [item 0](#oneOf_i0_refs_anyOf_i0) |
| [item 1](#oneOf_i0_refs_anyOf_i1) |

#### <a name="oneOf_i0_refs_anyOf_i0"></a>1.7.1. Property `root > oneOf > GateRepo > refs > anyOf > item 0`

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

| Each item of this array must be               | Description |
| --------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i0_refs_anyOf_i0_items) | -           |

##### <a name="oneOf_i0_refs_anyOf_i0_items"></a>1.7.1.1. root > oneOf > GateRepo > refs > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i0_refs_anyOf_i1"></a>1.7.2. Property `root > oneOf > GateRepo > refs > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_repo"></a>1.8. Property `root > oneOf > GateRepo > repo`

**Title:** Repo

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Optional echo of the repo name. When present it must equal the file path, lowercase. Default: omitted (the path is the identity).

| Any of(Option)                    |
| --------------------------------- |
| [item 0](#oneOf_i0_repo_anyOf_i0) |
| [item 1](#oneOf_i0_repo_anyOf_i1) |

#### <a name="oneOf_i0_repo_anyOf_i0"></a>1.8.1. Property `root > oneOf > GateRepo > repo > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i0_repo_anyOf_i1"></a>1.8.2. Property `root > oneOf > GateRepo > repo > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_schema"></a>1.9. Property `root > oneOf > GateRepo > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this file. Required; an unknown version is refused.

Specific value: `1`

### <a name="oneOf_i0_standing"></a>1.10. Property `root > oneOf > GateRepo > standing`

**Title:** Standing

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether this repo is readable at all times. true: it is, unless a deny pattern matches; false: it is not, even where a root wildcard allows it (ad hoc reads stay the root's call). Either replaces the root standing rules and `implied` for this repo. Default: inherit the root `read` rules.

| Any of(Option)                        |
| ------------------------------------- |
| [item 0](#oneOf_i0_standing_anyOf_i0) |
| [item 1](#oneOf_i0_standing_anyOf_i1) |

#### <a name="oneOf_i0_standing_anyOf_i0"></a>1.10.1. Property `root > oneOf > GateRepo > standing > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i0_standing_anyOf_i1"></a>1.10.2. Property `root > oneOf > GateRepo > standing > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i0_tier"></a>1.11. Property `root > oneOf > GateRepo > tier`

**Title:** Tier

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** The tier. `gate`: the git gate is the barrier and no token is minted. Required.

Specific value: `"gate"`

## <a name="oneOf_i1"></a>2. Property `root > oneOf > StandardRepo`

**Title:** StandardRepo

|                           |                      |
| ------------------------- | -------------------- |
| **Type**                  | `object`             |
| **Required**              | No                   |
| **Additional properties** | Not allowed          |
| **Defined in**            | #/$defs/StandardRepo |

**Description:** A repo on the ruleset-and-token path.

| Property                                          | Pattern | Type            | Deprecated | Definition | Title/Description |
| ------------------------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [accept_ci](#oneOf_i1_accept_ci )               | No      | boolean         | No         | -          | Accept Ci         |
| - [ci_read](#oneOf_i1_ci_read )                   | No      | Combination     | No         | -          | Ci Read           |
| - [labels](#oneOf_i1_labels )                     | No      | array of string | No         | -          | Labels            |
| - [per_repo_per_day](#oneOf_i1_per_repo_per_day ) | No      | Combination     | No         | -          | Per Repo Per Day  |
| - [project](#oneOf_i1_project )                   | No      | Combination     | No         | -          | Project           |
| - [repo](#oneOf_i1_repo )                         | No      | Combination     | No         | -          | Repo              |
| + [schema](#oneOf_i1_schema )                     | No      | const           | No         | -          | Schema            |
| - [standing](#oneOf_i1_standing )                 | No      | Combination     | No         | -          | Standing          |
| + [tier](#oneOf_i1_tier )                         | No      | const           | No         | -          | Tier              |

### <a name="oneOf_i1_accept_ci"></a>2.1. Property `root > oneOf > StandardRepo > accept_ci`

**Title:** Accept Ci

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** When true, workflows reachable from the namespace may run with secrets: the operator's decision for this repo. Default: false.

### <a name="oneOf_i1_ci_read"></a>2.2. Property `root > oneOf > StandardRepo > ci_read`

**Title:** Ci Read

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether push tokens for this repo also read checks and runs. Default: inherit the root value.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i1_ci_read_anyOf_i0) |
| [item 1](#oneOf_i1_ci_read_anyOf_i1) |

#### <a name="oneOf_i1_ci_read_anyOf_i0"></a>2.2.1. Property `root > oneOf > StandardRepo > ci_read > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i1_ci_read_anyOf_i1"></a>2.2.2. Property `root > oneOf > StandardRepo > ci_read > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i1_labels"></a>2.3. Property `root > oneOf > StandardRepo > labels`

**Title:** Labels

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Free tags that sweeps and nag vectors select on. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [labels items](#oneOf_i1_labels_items) | -           |

#### <a name="oneOf_i1_labels_items"></a>2.3.1. root > oneOf > StandardRepo > labels > labels items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i1_per_repo_per_day"></a>2.4. Property `root > oneOf > StandardRepo > per_repo_per_day`

**Title:** Per Repo Per Day

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Push tokens per day for this repo. Default: inherit the root value.

| Any of(Option)                                |
| --------------------------------------------- |
| [item 0](#oneOf_i1_per_repo_per_day_anyOf_i0) |
| [item 1](#oneOf_i1_per_repo_per_day_anyOf_i1) |

#### <a name="oneOf_i1_per_repo_per_day_anyOf_i0"></a>2.4.1. Property `root > oneOf > StandardRepo > per_repo_per_day > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

#### <a name="oneOf_i1_per_repo_per_day_anyOf_i1"></a>2.4.2. Property `root > oneOf > StandardRepo > per_repo_per_day > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i1_project"></a>2.5. Property `root > oneOf > StandardRepo > project`

**Title:** Project

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** The project this repo belongs to; a project's repo list is derived from these. Default: none.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i1_project_anyOf_i0) |
| [item 1](#oneOf_i1_project_anyOf_i1) |

#### <a name="oneOf_i1_project_anyOf_i0"></a>2.5.1. Property `root > oneOf > StandardRepo > project > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i1_project_anyOf_i1"></a>2.5.2. Property `root > oneOf > StandardRepo > project > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i1_repo"></a>2.6. Property `root > oneOf > StandardRepo > repo`

**Title:** Repo

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Optional echo of the repo name. When present it must equal the file path, lowercase. Default: omitted (the path is the identity).

| Any of(Option)                    |
| --------------------------------- |
| [item 0](#oneOf_i1_repo_anyOf_i0) |
| [item 1](#oneOf_i1_repo_anyOf_i1) |

#### <a name="oneOf_i1_repo_anyOf_i0"></a>2.6.1. Property `root > oneOf > StandardRepo > repo > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i1_repo_anyOf_i1"></a>2.6.2. Property `root > oneOf > StandardRepo > repo > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i1_schema"></a>2.7. Property `root > oneOf > StandardRepo > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this file. Required; an unknown version is refused.

Specific value: `1`

### <a name="oneOf_i1_standing"></a>2.8. Property `root > oneOf > StandardRepo > standing`

**Title:** Standing

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether this repo is readable at all times. true: it is, unless a deny pattern matches; false: it is not, even where a root wildcard allows it (ad hoc reads stay the root's call). Either replaces the root standing rules and `implied` for this repo. Default: inherit the root `read` rules.

| Any of(Option)                        |
| ------------------------------------- |
| [item 0](#oneOf_i1_standing_anyOf_i0) |
| [item 1](#oneOf_i1_standing_anyOf_i1) |

#### <a name="oneOf_i1_standing_anyOf_i0"></a>2.8.1. Property `root > oneOf > StandardRepo > standing > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i1_standing_anyOf_i1"></a>2.8.2. Property `root > oneOf > StandardRepo > standing > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i1_tier"></a>2.9. Property `root > oneOf > StandardRepo > tier`

**Title:** Tier

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** The tier. `standard`: rulesets confine the Pusher token to the push namespace. Required.

Specific value: `"standard"`

## <a name="oneOf_i2"></a>3. Property `root > oneOf > CriticalRepo`

**Title:** CriticalRepo

|                           |                      |
| ------------------------- | -------------------- |
| **Type**                  | `object`             |
| **Required**              | No                   |
| **Additional properties** | Not allowed          |
| **Defined in**            | #/$defs/CriticalRepo |

**Description:** A repo whose compromise would let an agent widen its own reach.

| Property                                          | Pattern | Type            | Deprecated | Definition           | Title/Description |
| ------------------------------------------------- | ------- | --------------- | ---------- | -------------------- | ----------------- |
| - [ci_read](#oneOf_i2_ci_read )                   | No      | Combination     | No         | -                    | Ci Read           |
| - [hardening](#oneOf_i2_hardening )               | No      | object          | No         | In #/$defs/Hardening | Hardening         |
| - [labels](#oneOf_i2_labels )                     | No      | array of string | No         | -                    | Labels            |
| - [per_repo_per_day](#oneOf_i2_per_repo_per_day ) | No      | Combination     | No         | -                    | Per Repo Per Day  |
| - [project](#oneOf_i2_project )                   | No      | Combination     | No         | -                    | Project           |
| - [repo](#oneOf_i2_repo )                         | No      | Combination     | No         | -                    | Repo              |
| + [schema](#oneOf_i2_schema )                     | No      | const           | No         | -                    | Schema            |
| - [standing](#oneOf_i2_standing )                 | No      | Combination     | No         | -                    | Standing          |
| - [static_workflows](#oneOf_i2_static_workflows ) | No      | array of string | No         | -                    | Static Workflows  |
| + [tier](#oneOf_i2_tier )                         | No      | const           | No         | -                    | Tier              |

### <a name="oneOf_i2_ci_read"></a>3.1. Property `root > oneOf > CriticalRepo > ci_read`

**Title:** Ci Read

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether push tokens for this repo also read checks and runs. Default: inherit the root value.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i2_ci_read_anyOf_i0) |
| [item 1](#oneOf_i2_ci_read_anyOf_i1) |

#### <a name="oneOf_i2_ci_read_anyOf_i0"></a>3.1.1. Property `root > oneOf > CriticalRepo > ci_read > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i2_ci_read_anyOf_i1"></a>3.1.2. Property `root > oneOf > CriticalRepo > ci_read > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_hardening"></a>3.2. Property `root > oneOf > CriticalRepo > hardening`

**Title:** Hardening

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Not allowed       |
| **Defined in**            | #/$defs/Hardening |

**Description:** What the daily sweep checks on this repo. Default: the sweep's strict baseline.

| Property                                                  | Pattern | Type        | Deprecated | Definition | Title/Description |
| --------------------------------------------------------- | ------- | ----------- | ---------- | ---------- | ----------------- |
| - [actions](#oneOf_i2_hardening_actions )                 | No      | Combination | No         | -          | Actions           |
| - [admin](#oneOf_i2_hardening_admin )                     | No      | Combination | No         | -          | Admin             |
| - [admin_bypass](#oneOf_i2_hardening_admin_bypass )       | No      | Combination | No         | -          | Admin Bypass      |
| - [allowed_actions](#oneOf_i2_hardening_allowed_actions ) | No      | Combination | No         | -          | Allowed Actions   |
| - [checks](#oneOf_i2_hardening_checks )                   | No      | Combination | No         | -          | Checks            |
| - [collaborators](#oneOf_i2_hardening_collaborators )     | No      | Combination | No         | -          | Collaborators     |
| - [environments](#oneOf_i2_hardening_environments )       | No      | Combination | No         | -          | Environments      |
| - [interaction](#oneOf_i2_hardening_interaction )         | No      | Combination | No         | -          | Interaction       |
| - [min_approvals](#oneOf_i2_hardening_min_approvals )     | No      | Combination | No         | -          | Min Approvals     |
| - [owners](#oneOf_i2_hardening_owners )                   | No      | Combination | No         | -          | Owners            |
| - [pin_actions](#oneOf_i2_hardening_pin_actions )         | No      | Combination | No         | -          | Pin Actions       |
| - [protect_tags](#oneOf_i2_hardening_protect_tags )       | No      | Combination | No         | -          | Protect Tags      |
| - [visibility](#oneOf_i2_hardening_visibility )           | No      | Combination | No         | -          | Visibility        |

#### <a name="oneOf_i2_hardening_actions"></a>3.2.1. Property `root > oneOf > CriticalRepo > hardening > actions`

**Title:** Actions

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** `selected`: only the listed actions may run; `any`: accepted, with a warning. Default: selected.

| Any of(Option)                                 |
| ---------------------------------------------- |
| [item 0](#oneOf_i2_hardening_actions_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_actions_anyOf_i1) |

##### <a name="oneOf_i2_hardening_actions_anyOf_i0"></a>3.2.1.1. Property `root > oneOf > CriticalRepo > hardening > actions > anyOf > item 0`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

Must be one of:
* "selected"
* "any"

##### <a name="oneOf_i2_hardening_actions_anyOf_i1"></a>3.2.1.2. Property `root > oneOf > CriticalRepo > hardening > actions > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_admin"></a>3.2.2. Property `root > oneOf > CriticalRepo > hardening > admin`

**Title:** Admin

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** This repo's administrator. Default: the repo owner.

| Any of(Option)                               |
| -------------------------------------------- |
| [item 0](#oneOf_i2_hardening_admin_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_admin_anyOf_i1) |

##### <a name="oneOf_i2_hardening_admin_anyOf_i0"></a>3.2.2.1. Property `root > oneOf > CriticalRepo > hardening > admin > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_admin_anyOf_i1"></a>3.2.2.2. Property `root > oneOf > CriticalRepo > hardening > admin > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_admin_bypass"></a>3.2.3. Property `root > oneOf > CriticalRepo > hardening > admin_bypass`

**Title:** Admin Bypass

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** false: a ruleset with no bypass actor is intended. Default: true (the sweep warns and prints the command that adds the admin role in pull-request mode).

| Any of(Option)                                      |
| --------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_admin_bypass_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_admin_bypass_anyOf_i1) |

##### <a name="oneOf_i2_hardening_admin_bypass_anyOf_i0"></a>3.2.3.1. Property `root > oneOf > CriticalRepo > hardening > admin_bypass > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

##### <a name="oneOf_i2_hardening_admin_bypass_anyOf_i1"></a>3.2.3.2. Property `root > oneOf > CriticalRepo > hardening > admin_bypass > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_allowed_actions"></a>3.2.4. Property `root > oneOf > CriticalRepo > hardening > allowed_actions`

**Title:** Allowed Actions

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Third-party actions a `selected` repo may run, as `owner/repo@*` patterns; the repo's allowlist must equal this list. Default: none.

| Any of(Option)                                         |
| ------------------------------------------------------ |
| [item 0](#oneOf_i2_hardening_allowed_actions_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_allowed_actions_anyOf_i1) |

##### <a name="oneOf_i2_hardening_allowed_actions_anyOf_i0"></a>3.2.4.1. Property `root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 0`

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

| Each item of this array must be                                    | Description |
| ------------------------------------------------------------------ | ----------- |
| [item 0 items](#oneOf_i2_hardening_allowed_actions_anyOf_i0_items) | -           |

###### <a name="oneOf_i2_hardening_allowed_actions_anyOf_i0_items"></a>3.2.4.1.1. root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_allowed_actions_anyOf_i1"></a>3.2.4.2. Property `root > oneOf > CriticalRepo > hardening > allowed_actions > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_checks"></a>3.2.5. Property `root > oneOf > CriticalRepo > hardening > checks`

**Title:** Checks

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Status checks that must be required on the default branch. Default: at least one. An empty list means none are set up yet.

| Any of(Option)                                |
| --------------------------------------------- |
| [item 0](#oneOf_i2_hardening_checks_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_checks_anyOf_i1) |

##### <a name="oneOf_i2_hardening_checks_anyOf_i0"></a>3.2.5.1. Property `root > oneOf > CriticalRepo > hardening > checks > anyOf > item 0`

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

| Each item of this array must be                           | Description |
| --------------------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i2_hardening_checks_anyOf_i0_items) | -           |

###### <a name="oneOf_i2_hardening_checks_anyOf_i0_items"></a>3.2.5.1.1. root > oneOf > CriticalRepo > hardening > checks > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_checks_anyOf_i1"></a>3.2.5.2. Property `root > oneOf > CriticalRepo > hardening > checks > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_collaborators"></a>3.2.6. Property `root > oneOf > CriticalRepo > hardening > collaborators`

**Title:** Collaborators

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Extra logins with direct access (the administrator always may). Default: none.

| Any of(Option)                                       |
| ---------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_collaborators_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_collaborators_anyOf_i1) |

##### <a name="oneOf_i2_hardening_collaborators_anyOf_i0"></a>3.2.6.1. Property `root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 0`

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

| Each item of this array must be                                  | Description |
| ---------------------------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i2_hardening_collaborators_anyOf_i0_items) | -           |

###### <a name="oneOf_i2_hardening_collaborators_anyOf_i0_items"></a>3.2.6.1.1. root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_collaborators_anyOf_i1"></a>3.2.6.2. Property `root > oneOf > CriticalRepo > hardening > collaborators > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_environments"></a>3.2.7. Property `root > oneOf > CriticalRepo > hardening > environments`

**Title:** Environments

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Environments that must exist with the administrator as a required reviewer. Default: none.

| Any of(Option)                                      |
| --------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_environments_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_environments_anyOf_i1) |

##### <a name="oneOf_i2_hardening_environments_anyOf_i0"></a>3.2.7.1. Property `root > oneOf > CriticalRepo > hardening > environments > anyOf > item 0`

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

| Each item of this array must be                                 | Description |
| --------------------------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i2_hardening_environments_anyOf_i0_items) | -           |

###### <a name="oneOf_i2_hardening_environments_anyOf_i0_items"></a>3.2.7.1.1. root > oneOf > CriticalRepo > hardening > environments > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_environments_anyOf_i1"></a>3.2.7.2. Property `root > oneOf > CriticalRepo > hardening > environments > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_interaction"></a>3.2.8. Property `root > oneOf > CriticalRepo > hardening > interaction`

**Title:** Interaction

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Public repos: who may open pull requests, issues and comments (`collaborators_only`). Default: not checked.

| Any of(Option)                                     |
| -------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_interaction_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_interaction_anyOf_i1) |

##### <a name="oneOf_i2_hardening_interaction_anyOf_i0"></a>3.2.8.1. Property `root > oneOf > CriticalRepo > hardening > interaction > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_interaction_anyOf_i1"></a>3.2.8.2. Property `root > oneOf > CriticalRepo > hardening > interaction > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_min_approvals"></a>3.2.9. Property `root > oneOf > CriticalRepo > hardening > min_approvals`

**Title:** Min Approvals

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Required approving reviews; 0 is fine for a solo owner. Default: the sweep's baseline.

| Any of(Option)                                       |
| ---------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_min_approvals_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_min_approvals_anyOf_i1) |

##### <a name="oneOf_i2_hardening_min_approvals_anyOf_i0"></a>3.2.9.1. Property `root > oneOf > CriticalRepo > hardening > min_approvals > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 0 |

##### <a name="oneOf_i2_hardening_min_approvals_anyOf_i1"></a>3.2.9.2. Property `root > oneOf > CriticalRepo > hardening > min_approvals > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_owners"></a>3.2.10. Property `root > oneOf > CriticalRepo > hardening > owners`

**Title:** Owners

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Extra CODEOWNERS owners (the administrator owns everything). Default: none.

| Any of(Option)                                |
| --------------------------------------------- |
| [item 0](#oneOf_i2_hardening_owners_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_owners_anyOf_i1) |

##### <a name="oneOf_i2_hardening_owners_anyOf_i0"></a>3.2.10.1. Property `root > oneOf > CriticalRepo > hardening > owners > anyOf > item 0`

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

| Each item of this array must be                           | Description |
| --------------------------------------------------------- | ----------- |
| [item 0 items](#oneOf_i2_hardening_owners_anyOf_i0_items) | -           |

###### <a name="oneOf_i2_hardening_owners_anyOf_i0_items"></a>3.2.10.1.1. root > oneOf > CriticalRepo > hardening > owners > anyOf > item 0 > item 0 items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

##### <a name="oneOf_i2_hardening_owners_anyOf_i1"></a>3.2.10.2. Property `root > oneOf > CriticalRepo > hardening > owners > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_pin_actions"></a>3.2.11. Property `root > oneOf > CriticalRepo > hardening > pin_actions`

**Title:** Pin Actions

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** true: GitHub must enforce SHA pinning and an unpinned third-party action fails; otherwise it warns. Default: false.

| Any of(Option)                                     |
| -------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_pin_actions_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_pin_actions_anyOf_i1) |

##### <a name="oneOf_i2_hardening_pin_actions_anyOf_i0"></a>3.2.11.1. Property `root > oneOf > CriticalRepo > hardening > pin_actions > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

##### <a name="oneOf_i2_hardening_pin_actions_anyOf_i1"></a>3.2.11.2. Property `root > oneOf > CriticalRepo > hardening > pin_actions > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_protect_tags"></a>3.2.12. Property `root > oneOf > CriticalRepo > hardening > protect_tags`

**Title:** Protect Tags

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** true: a tag ruleset must exist (release tags). Default: false.

| Any of(Option)                                      |
| --------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_protect_tags_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_protect_tags_anyOf_i1) |

##### <a name="oneOf_i2_hardening_protect_tags_anyOf_i0"></a>3.2.12.1. Property `root > oneOf > CriticalRepo > hardening > protect_tags > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

##### <a name="oneOf_i2_hardening_protect_tags_anyOf_i1"></a>3.2.12.2. Property `root > oneOf > CriticalRepo > hardening > protect_tags > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

#### <a name="oneOf_i2_hardening_visibility"></a>3.2.13. Property `root > oneOf > CriticalRepo > hardening > visibility`

**Title:** Visibility

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Fail the sweep if the repo is not this. Default: not checked.

| Any of(Option)                                    |
| ------------------------------------------------- |
| [item 0](#oneOf_i2_hardening_visibility_anyOf_i0) |
| [item 1](#oneOf_i2_hardening_visibility_anyOf_i1) |

##### <a name="oneOf_i2_hardening_visibility_anyOf_i0"></a>3.2.13.1. Property `root > oneOf > CriticalRepo > hardening > visibility > anyOf > item 0`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

Must be one of:
* "public"
* "private"

##### <a name="oneOf_i2_hardening_visibility_anyOf_i1"></a>3.2.13.2. Property `root > oneOf > CriticalRepo > hardening > visibility > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_labels"></a>3.3. Property `root > oneOf > CriticalRepo > labels`

**Title:** Labels

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Free tags that sweeps and nag vectors select on. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [labels items](#oneOf_i2_labels_items) | -           |

#### <a name="oneOf_i2_labels_items"></a>3.3.1. root > oneOf > CriticalRepo > labels > labels items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i2_per_repo_per_day"></a>3.4. Property `root > oneOf > CriticalRepo > per_repo_per_day`

**Title:** Per Repo Per Day

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Push tokens per day for this repo. Default: inherit the root value.

| Any of(Option)                                |
| --------------------------------------------- |
| [item 0](#oneOf_i2_per_repo_per_day_anyOf_i0) |
| [item 1](#oneOf_i2_per_repo_per_day_anyOf_i1) |

#### <a name="oneOf_i2_per_repo_per_day_anyOf_i0"></a>3.4.1. Property `root > oneOf > CriticalRepo > per_repo_per_day > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 1 |

#### <a name="oneOf_i2_per_repo_per_day_anyOf_i1"></a>3.4.2. Property `root > oneOf > CriticalRepo > per_repo_per_day > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_project"></a>3.5. Property `root > oneOf > CriticalRepo > project`

**Title:** Project

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** The project this repo belongs to; a project's repo list is derived from these. Default: none.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i2_project_anyOf_i0) |
| [item 1](#oneOf_i2_project_anyOf_i1) |

#### <a name="oneOf_i2_project_anyOf_i0"></a>3.5.1. Property `root > oneOf > CriticalRepo > project > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i2_project_anyOf_i1"></a>3.5.2. Property `root > oneOf > CriticalRepo > project > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_repo"></a>3.6. Property `root > oneOf > CriticalRepo > repo`

**Title:** Repo

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Optional echo of the repo name. When present it must equal the file path, lowercase. Default: omitted (the path is the identity).

| Any of(Option)                    |
| --------------------------------- |
| [item 0](#oneOf_i2_repo_anyOf_i0) |
| [item 1](#oneOf_i2_repo_anyOf_i1) |

#### <a name="oneOf_i2_repo_anyOf_i0"></a>3.6.1. Property `root > oneOf > CriticalRepo > repo > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i2_repo_anyOf_i1"></a>3.6.2. Property `root > oneOf > CriticalRepo > repo > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_schema"></a>3.7. Property `root > oneOf > CriticalRepo > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this file. Required; an unknown version is refused.

Specific value: `1`

### <a name="oneOf_i2_standing"></a>3.8. Property `root > oneOf > CriticalRepo > standing`

**Title:** Standing

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether this repo is readable at all times. true: it is, unless a deny pattern matches; false: it is not, even where a root wildcard allows it (ad hoc reads stay the root's call). Either replaces the root standing rules and `implied` for this repo. Default: inherit the root `read` rules.

| Any of(Option)                        |
| ------------------------------------- |
| [item 0](#oneOf_i2_standing_anyOf_i0) |
| [item 1](#oneOf_i2_standing_anyOf_i1) |

#### <a name="oneOf_i2_standing_anyOf_i0"></a>3.8.1. Property `root > oneOf > CriticalRepo > standing > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i2_standing_anyOf_i1"></a>3.8.2. Property `root > oneOf > CriticalRepo > standing > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i2_static_workflows"></a>3.9. Property `root > oneOf > CriticalRepo > static_workflows`

**Title:** Static Workflows

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Workflow files that are static (lint, schema, dry run) and so allowed on the namespace. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                            | Description |
| ---------------------------------------------------------- | ----------- |
| [static_workflows items](#oneOf_i2_static_workflows_items) | -           |

#### <a name="oneOf_i2_static_workflows_items"></a>3.9.1. root > oneOf > CriticalRepo > static_workflows > static_workflows items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i2_tier"></a>3.10. Property `root > oneOf > CriticalRepo > tier`

**Title:** Tier

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** The tier. `critical`: never implied by a wildcard, static-only CI, admin bypass in pull-request mode only. Required.

Specific value: `"critical"`

## <a name="oneOf_i3"></a>4. Property `root > oneOf > PolicyRepo`

**Title:** PolicyRepo

|                           |                    |
| ------------------------- | ------------------ |
| **Type**                  | `object`           |
| **Required**              | No                 |
| **Additional properties** | Not allowed        |
| **Defined in**            | #/$defs/PolicyRepo |

**Description:** The policy remote itself, path-restricted.

| Property                          | Pattern | Type            | Deprecated | Definition | Title/Description |
| --------------------------------- | ------- | --------------- | ---------- | ---------- | ----------------- |
| - [labels](#oneOf_i3_labels )     | No      | array of string | No         | -          | Labels            |
| - [paths](#oneOf_i3_paths )       | No      | array of string | No         | -          | Paths             |
| - [project](#oneOf_i3_project )   | No      | Combination     | No         | -          | Project           |
| - [repo](#oneOf_i3_repo )         | No      | Combination     | No         | -          | Repo              |
| + [schema](#oneOf_i3_schema )     | No      | const           | No         | -          | Schema            |
| - [standing](#oneOf_i3_standing ) | No      | Combination     | No         | -          | Standing          |
| + [tier](#oneOf_i3_tier )         | No      | const           | No         | -          | Tier              |

### <a name="oneOf_i3_labels"></a>4.1. Property `root > oneOf > PolicyRepo > labels`

**Title:** Labels

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Free tags that sweeps and nag vectors select on. Default: none.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be        | Description |
| -------------------------------------- | ----------- |
| [labels items](#oneOf_i3_labels_items) | -           |

#### <a name="oneOf_i3_labels_items"></a>4.1.1. root > oneOf > PolicyRepo > labels > labels items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i3_paths"></a>4.2. Property `root > oneOf > PolicyRepo > paths`

**Title:** Paths

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of string` |
| **Required** | No                |

**Description:** Paths an agent PR may touch. One that reaches a never-writable path is refused [policy-paths-floor]. Default: workflows, apps and capabilities.

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be      | Description |
| ------------------------------------ | ----------- |
| [paths items](#oneOf_i3_paths_items) | -           |

#### <a name="oneOf_i3_paths_items"></a>4.2.1. root > oneOf > PolicyRepo > paths > paths items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

### <a name="oneOf_i3_project"></a>4.3. Property `root > oneOf > PolicyRepo > project`

**Title:** Project

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** The project this repo belongs to; a project's repo list is derived from these. Default: none.

| Any of(Option)                       |
| ------------------------------------ |
| [item 0](#oneOf_i3_project_anyOf_i0) |
| [item 1](#oneOf_i3_project_anyOf_i1) |

#### <a name="oneOf_i3_project_anyOf_i0"></a>4.3.1. Property `root > oneOf > PolicyRepo > project > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i3_project_anyOf_i1"></a>4.3.2. Property `root > oneOf > PolicyRepo > project > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i3_repo"></a>4.4. Property `root > oneOf > PolicyRepo > repo`

**Title:** Repo

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Optional echo of the repo name. When present it must equal the file path, lowercase. Default: omitted (the path is the identity).

| Any of(Option)                    |
| --------------------------------- |
| [item 0](#oneOf_i3_repo_anyOf_i0) |
| [item 1](#oneOf_i3_repo_anyOf_i1) |

#### <a name="oneOf_i3_repo_anyOf_i0"></a>4.4.1. Property `root > oneOf > PolicyRepo > repo > anyOf > item 0`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

#### <a name="oneOf_i3_repo_anyOf_i1"></a>4.4.2. Property `root > oneOf > PolicyRepo > repo > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i3_schema"></a>4.5. Property `root > oneOf > PolicyRepo > schema`

**Title:** Schema

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** Schema version of this file. Required; an unknown version is refused.

Specific value: `1`

### <a name="oneOf_i3_standing"></a>4.6. Property `root > oneOf > PolicyRepo > standing`

**Title:** Standing

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Default**               | `null`           |

**Description:** Whether this repo is readable at all times. true: it is, unless a deny pattern matches; false: it is not, even where a root wildcard allows it (ad hoc reads stay the root's call). Either replaces the root standing rules and `implied` for this repo. Default: inherit the root `read` rules.

| Any of(Option)                        |
| ------------------------------------- |
| [item 0](#oneOf_i3_standing_anyOf_i0) |
| [item 1](#oneOf_i3_standing_anyOf_i1) |

#### <a name="oneOf_i3_standing_anyOf_i0"></a>4.6.1. Property `root > oneOf > PolicyRepo > standing > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

#### <a name="oneOf_i3_standing_anyOf_i1"></a>4.6.2. Property `root > oneOf > PolicyRepo > standing > anyOf > item 1`

|              |        |
| ------------ | ------ |
| **Type**     | `null` |
| **Required** | No     |

### <a name="oneOf_i3_tier"></a>4.7. Property `root > oneOf > PolicyRepo > tier`

**Title:** Tier

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | Yes     |

**Description:** The tier. `policy`: agent PRs may touch only `paths`, and the repo must require the agent-paths check. Required.

Specific value: `"policy"`

----------------------------------------------------------------------------------------------------------------------------
