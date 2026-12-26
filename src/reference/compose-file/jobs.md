---
title: Jobs
description: Explore all the attributes the jobs top-level element can have,
  including triggers and schedules.
---

# Jobs

> **Availability:** Experimental  
> **Requires:** Docker Compose 5.8.0 and later, and Docker Engine [29.10.0](/engine/release-notes/29#29100) and later with the [jobs extension](/engine/daemon/jobs#turn-on-the-jobs-extension) turned on

> [!IMPORTANT]
>
> Jobs is experimental and needs the
> [jobs extension](/engine/daemon/jobs#turn-on-the-jobs-extension)
> turned on in Docker Engine.

The top-level `jobs` element declares containers that run to completion, such
as database migrations and backups. A job runs when you start it with
`docker compose run`, on a cron schedule, or both. Docker Engine records every
execution of a job with its state and exit code.

`jobs` is a map whose keys are job names and whose values are job definitions.
Job names can contain letters, digits, `.`, `_`, and `-`.

Jobs and services share one namespace. A name can't belong to both a service
and a job, so a name always refers to a single element, for example as the
target of a `depends_on` entry or of `docker compose run`. Compose returns an
error when a service and a job have the same name.

Services, jobs, and init containers share many attributes. Each attribute is documented once, on one of the following pages.

| Page | Services | Jobs | `pre_start` init containers |
| ---- | :------: | :--: | :-------------------------: |
| [Container specification](/reference/compose-file/container-spec) | ✓ | ✓ | ✓ |
| [Workload specification](/reference/compose-file/workload-spec) | ✓ | ✓ | |
| [Services](/reference/compose-file/services) | ✓ | | |
| [Jobs](/reference/compose-file/jobs) | | ✓ | |

- The container specification covers the attributes of a single container, such as `image`, `command`, and `environment`.
- The workload specification covers how Compose builds, exposes, and health-checks a workload, which can be a service or a job, and whether it is included in a given run. It uses attributes such as `build`, `ports`, `healthcheck`, and `profiles`.

Some attributes are shared but behave differently for services and jobs: [`depends_on`](/reference/compose-file/workload-spec#depends_on) and [`extends`](/reference/compose-file/workload-spec#extends). The workload specification describes each difference.

## Example

The following example declares a manual job and a scheduled job. Docker Engine
runs `sync` every 5 minutes, waits for a run in progress to finish before it
starts the next one, and skips the runs it missed while it was stopped:

```yaml
jobs:
  migrate:
    image: example/migrations
    triggers:
      manual: true

  sync:
    image: example/sync
    triggers:
      schedule:
        - cron: "*/5 * * * *"
          concurrency: queue
          missed_fires: skip
```

## Attributes

### `triggers`

`triggers` defines when the job runs. It's required, and it must set `manual` or `schedule`.

#### `manual`

`triggers.manual` sets whether you can start the job with
`docker compose run`. It's a boolean:

- Not set: you can start the job manually. This is the default.
- `true`: manual invocation is the job's trigger. Use it for a job that has no schedule. Compose rejects `manual: true` together with `schedule`, because the job would then declare two triggers.
- `false`: you can't start the job manually. `docker compose run` fails,
  including when another job depends on this one. Pair it with a `schedule`, otherwise the job never runs.

```yaml
jobs:
  rotate-logs:
    image: example/rotate
    triggers:
      manual: false
      schedule:
        - cron: "0 0 1 * *"
```

#### `schedule`

`triggers.schedule` is a list of schedules on which Docker Engine runs the job.
Compose supports one entry for each job. An entry is either a cron expression
written as a string, or a mapping with the attributes that follow.

The following two jobs have the same schedule:

```yaml
jobs:
  short-syntax:
    image: example/job
    triggers:
      schedule:
        - "*/10 * * * *"

  long-syntax:
    image: example/job
    triggers:
      schedule:
        - cron: "*/10 * * * *"
```

A manual run of a scheduled job is an extra run. It doesn't change the time of
the next scheduled run.

Docker Engine parses the cron expression when `docker compose up` registers the
job, so an invalid expression fails then and not when Compose loads the file. A
second entry fails at the same moment.

##### `cron`

`cron` is required. It's a crontab expression with five fields separated by
spaces: minute, hour, day of the month, month, and day of the week.

| Field        | Accepted values               |
| ------------ | ----------------------------- |
| Minute       | 0-59                          |
| Hour         | 0-23                          |
| Day of month | 1-31                          |
| Month        | 1-12                          |
| Day of week  | 0-7, where 0 and 7 are Sunday |

Each field accepts numbers, lists such as `1,15`, ranges such as `1-5`, and
steps such as `*/10` or `0-30/10`. Names such as `mon` or `jan` and shortcuts
such as `@daily` aren't supported. When both the day of the month and the day
of the week are restricted, the job runs on days that match either field.

##### `timezone`

`timezone` is the IANA time zone name that Docker Engine uses to evaluate
`cron`, for example `Europe/Paris`. When it's not set, Docker Engine uses UTC.

##### `concurrency`

`concurrency` sets what happens when the schedule fires while the previous run
of the job is still in progress. The value is one of:

- `forbid` skips the new run. This is the default.
- `queue` waits for the current run to finish and then starts a single new
  run.

##### `missed_fires`

`missed_fires` sets what happens to runs that were due while Docker Engine was
stopped. The value is one of:

- `one` starts a single catch-up run when Docker Engine starts again. This is
  the default.
- `skip` drops the missed runs.

## Additional resources

- For a walkthrough, see [Run jobs in Compose](/compose/how-tos/jobs).
- To turn on jobs in Docker Engine, see [Manage jobs in Docker Engine](/engine/daemon/jobs).
- For how jobs interact with profiles, see [Profiles](/reference/compose-file/workload-spec#profiles).
