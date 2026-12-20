<script lang="ts">
  import { fetchClientGet, fetchClientGetWithoutToken } from '$lib/fetchClient';
  import { onMount } from 'svelte';
  import type { NoteWithContentType } from '../../types';
  import Card from '../../components/Card.svelte';
  import Loader from '../../components/Loader.svelte';
  import { slide } from 'svelte/transition';
  import { sessionToken } from '../../stores';

  let notesData: Array<NoteWithContentType>;
  let isLongLoading = false;

  const loadNotes = async () => {
    try {
      const raw = await fetchClientGetWithoutToken('/notes');
      notesData = raw.data as Array<NoteWithContentType>;
      isLongLoading = false;
    } catch (e) {
      console.log(e);
    }
  };

  const loadAllNotes = async () => {
    try {
      const raw = await fetchClientGet('/notes', $sessionToken.accessToken, {
        is_published__list: [true, false]
      });
      notesData = raw.data as Array<NoteWithContentType>;
      isLongLoading = false;
    } catch (e) {
      console.log(e);
    }
  };

  const checkLoading = () => {
    if (notesData) {
      isLongLoading = false;
    } else {
      isLongLoading = true;
    }
  };

  onMount(() => {
    if (!$sessionToken.accessToken || $sessionToken.expiry < new Date()) {
      loadNotes();
    } else {
      loadAllNotes();
    }
    setTimeout(() => {
      checkLoading();
    }, 3000);
  });
</script>

<p class="sheets__description">
  There’s no strict rule for what ends up here — it’s just a <span class="highlight"
    >mix of code snippets</span
  > I’ve found handy over time. Some are super simple, others a bit more complex. A few came from real-world
  projects, while others are just results from studying or experimenting. I put them here for easy access
  when needed.
</p>

{#if isLongLoading}
  <div class="sheets__notif" transition:slide={{ duration: 250 }}>
    <p>⚡ Waking up the server... this might take a few seconds...</p>
  </div>
{/if}

<div class="sheets__list">
  {#if notesData}
    {#each notesData as card}
      <a href={`/notes/${card.id}`}><Card noteData={card} /></a>
    {/each}
  {:else}
    <Loader />
  {/if}
</div>

<style lang="scss">
  .notes {
    &__description {
      font-size: 18px;
      font-weight: 300;
      color: #fff;
      margin-bottom: 10px;
      text-align: center;
      margin-bottom: 35px;

      .highlight {
        font-size: 24px;
        color: #42b883;
      }
    }

    &__notif {
      display: flex;
      justify-content: center;
      align-items: center;
      width: calc(100% - 40px);
      max-width: 500px;
      margin: 0 auto;
      padding: 20px;
      background-color: #42b883;
      color: #fff;
      font-size: 18px;
      font-weight: 400;
      border-radius: 5px;
      position: absolute;
      bottom: 25px;
      left: 10px;

      p {
        margin: 0;
      }
    }

    &__list {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      align-content: flex-start;

      a {
        text-decoration: inherit;
        color: inherit;
        cursor: auto;
        width: 100%;
        max-width: 300px;
      }
    }
  }
</style>
