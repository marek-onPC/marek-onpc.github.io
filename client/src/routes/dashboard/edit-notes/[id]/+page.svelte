<script lang="ts">
  import { page } from '$app/stores';
  import { fetchClientDelete, fetchClientGet, fetchClientPatch } from '$lib/fetchClient';
  import { onMount } from 'svelte';
  import { isSafari, sessionToken } from '../../../../stores';
  import type { NoteWithContentType } from '../../../../types.js';
  import Loader from '../../../../components/Loader.svelte';
  import Modal from '../../../../components/Modal.svelte';
  import { goto } from '$app/navigation';
  import Checkbox from '../../../../components/Checkbox.svelte';
  import { switchPlaces } from '$lib/arrays';
  import { flip } from 'svelte/animate';

  // Prism
  import '../[id]/prism.css';
  import Prism from 'prismjs';
  import 'prismjs/components/prism-markup.js';
  import 'prismjs/components/prism-markdown.js';
  import 'prismjs/components/prism-python.js';
  import 'prismjs/components/prism-javascript.js';
  import 'prismjs/components/prism-jsx.js';
  import 'prismjs/components/prism-typescript.js';
  import 'prismjs/components/prism-tsx.js';
  import 'prismjs/components/prism-swift.js';
  import 'prismjs/components/prism-css.js';
  import 'prismjs/components/prism-scss.js';
  import 'prismjs/components/prism-go.js';
  import 'prismjs/components/prism-java.js';
  import 'prism-svelte';

  const noteId = $page.params.id;
  let isOpenedDeleteModal: boolean = false;
  let isDeleted: boolean = false;
  let initNoteData: NoteWithContentType;
  let updatedNoteData: NoteWithContentType;

  const getCodeLanguage = () => {
    const language = updatedNoteData.language;
    return language && Prism.languages[language] ? language : 'markup';
  };

  const loadNote = async () => {
    try {
      const note = await fetchClientGet(`/notes/${noteId}`, $sessionToken.accessToken);
      initNoteData = note.data as NoteWithContentType;
      updatedNoteData = structuredClone(initNoteData);
    } catch (e) {
      console.log(e);
    }
  };

  const updateNote = async () => {
    try {
      await fetchClientPatch(`/notes/${noteId}`, $sessionToken.accessToken, {
        title: updatedNoteData.title,
        language: updatedNoteData.language,
        is_published: updatedNoteData.is_published,
        cards: updatedNoteData.cards
      });
      initNoteData = structuredClone(updatedNoteData);
    } catch (e) {
      console.log(e);
    }
  };

  const deleteNote = async () => {
    try {
      await fetchClientDelete(`/notes/${noteId}`, $sessionToken.accessToken);
      isDeleted = true;
      isOpenedDeleteModal = false;
      goto('/dashboard');
    } catch (e) {
      console.log(e);
    }
  };

  const addNoteCard = async () => {
    !updatedNoteData.cards
      ? (updatedNoteData.cards = [{ subtitle: '', content: '' }])
      : (updatedNoteData.cards = [...updatedNoteData.cards, { subtitle: '', content: '' }]);
  };

  const removeNoteCard = async (indexToRemove: number) => {
    if (updatedNoteData.cards) {
      const afterRemoval = updatedNoteData.cards.filter((_, index) => {
        return index !== indexToRemove;
      });

      updatedNoteData.cards = [...afterRemoval];

      const focusedElement = document.activeElement as HTMLElement | null;
      if (focusedElement) {
        focusedElement.blur();
      }
    }
  };

  const syncCodeScroll = (event: Event) => {
    const editor = event.currentTarget;
    const highlightedCode =
      editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement
        ? editor.previousElementSibling
        : null;

    if (
      (editor instanceof HTMLTextAreaElement || editor instanceof HTMLInputElement) &&
      highlightedCode instanceof HTMLElement
    ) {
      highlightedCode.scrollTop = editor.scrollTop;
      highlightedCode.scrollLeft = editor.scrollLeft;
    }
  };

  onMount(() => {
    loadNote();
  });
</script>

<div class="update__page">
  {#if isOpenedDeleteModal}
    <Modal
      bind:isOpened={isOpenedDeleteModal}
      text={`Would you like to delete ${updatedNoteData.title} note?`}
      callback={deleteNote}
    />
  {/if}
  {#if initNoteData && !isDeleted}
    <div class="update__header">
      <div class="update__title-wrapper">
        <input name="title" type="text" class="update__title" bind:value={updatedNoteData.title} />
        <label for="title">title</label>
      </div>
      <div class="update__language-wrapper">
        <input
          name="language"
          type="text"
          class="update__language"
          bind:value={updatedNoteData.language}
        />
        <label for="language">language</label>
      </div>
      <Checkbox title="Publish" bind:isChecked={updatedNoteData.is_published} />
      <button
        class={`button update__delete ${$isSafari ? '--safari' : ''}`}
        on:click={() => (isOpenedDeleteModal = true)}>
                      <svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">
                <path d="M2 4h12M6 4V2.5h4V4m2 0-.7 9H4.7L4 4m2.5 2v5m3-5v5" />
              </svg>
      </button
      >
    </div>
    {#if updatedNoteData.cards}
      {#each updatedNoteData.cards as card, index (card)}
        <div class="update__edit-card-wrapper" animate:flip={{ duration: 250 }}>
          <div class="update__edit-card-title-editor">
            <pre class="language-markdown" aria-hidden="true"><code
                class="language-markdown"
                >{@html Prism.highlight(
                  card.subtitle,
                  Prism.languages.markdown,
                  'markdown'
                )}</code
              ></pre>
            <input
              class="update__edit-card-title"
              placeholder="Card title (Markdown)"
              name={`${updatedNoteData.id}_${index}_title`}
              id={`${updatedNoteData.id}_${index}_title`}
              bind:value={card.subtitle}
              spellcheck="false"
              on:scroll={syncCodeScroll}
            />
          </div>
          <div class="update__card-actions">
            {#if index > 0}
              <button
                class="update__move-up-card"
                aria-label="Move card up"
                title="Move card up"
                on:click={() =>
                  (updatedNoteData.cards = switchPlaces(
                    updatedNoteData.cards || [],
                    index,
                    index - 1
                  ))}>▲</button
              >
            {/if}
            {#if index < updatedNoteData.cards.length - 1}
              <button
                class="update__move-down-card"
                aria-label="Move card down"
                title="Move card down"
                on:click={() =>
                  (updatedNoteData.cards = switchPlaces(
                    updatedNoteData.cards || [],
                    index,
                    index + 1
                  ))}>▼</button
              >
            {/if}
            <button
              class="update__remove-card"
              aria-label="Remove card"
              title="Remove card"
              on:click={() => removeNoteCard(index)}
            >
              <svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">
                <path d="M2 4h12M6 4V2.5h4V4m2 0-.7 9H4.7L4 4m2.5 2v5m3-5v5" />
              </svg>
            </button>
          </div>
          <div class="update__edit-card-editor">
            <pre class={`language-${getCodeLanguage()}`} aria-hidden="true"><code
                class={`language-${getCodeLanguage()}`}
                >{@html Prism.highlight(
                  card.content,
                  Prism.languages[getCodeLanguage()],
                  getCodeLanguage()
                )}</code
              ></pre>
            <textarea
              class="update__edit-card-content"
              placeholder="Write the card content here..."
              name={`${updatedNoteData.id}_${index}`}
              id={`${updatedNoteData.id}_${index}`}
              bind:value={card.content}
              spellcheck="false"
              on:scroll={syncCodeScroll}
            />
          </div>
        </div>
      {/each}
    {/if}

    <button class="button update__add" on:click={addNoteCard}>+</button>
    {#if JSON.stringify(initNoteData) !== JSON.stringify(updatedNoteData)}
      <button class="button update__save" on:click={updateNote}>Save</button>
    {/if}
  {:else}
    <Loader />
  {/if}
</div>

<style lang="scss">
  .update {
    &__page {
      display: flex;
      flex-direction: column;
      width: auto;
    }

    &__header {
      display: flex;
      width: auto;
    }

    &__title,
    &__language {
      width: 100%;
      font-size: 18px;
      font-weight: 600;
      text-align: center;
      padding: 25px 10px 10px;
      margin: 0 10px 35px 0;
      border: 0;
      border-radius: 2px;
      transition: 0.25s ease-in-out;

      &:focus {
        outline: none;
      }
    }

    &__language {
      margin: 0px 10px 35px 10px;
      width: 100px !important;
    }

    &__title-wrapper {
      width: 100% !important;
    }

    &__delete {
      color: #fff;
      background-color: rgb(165, 2, 2);
      height: 56px !important;
      width: 74px;
      font-weight: 800;
      font-size: 24px;
      line-height: 22px;
      transition: 0.25s ease-in-out;
      cursor: pointer;
      border-width: 0px;
      border-radius: 2px;
      margin-left: 20px;
      padding: 7.5px;

      svg {
        width: 18px;
        height: 18px;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.5;
        stroke-linecap: round;
        stroke-linejoin: round;
      }

      &:hover {
        background-color: rgb(107, 9, 9);
      }

      &.--safari {
        font-size: 40px;
        padding-top: 2px;
      }
    }

    &__edit-card-title::placeholder,
    &__edit-card-content::placeholder {
      color: #aeb8c2;
      opacity: 0.7;
      -webkit-text-fill-color: #aeb8c2;
    }

    &__edit-card-title-editor {
      position: relative;
      transition: 0.25s ease-in-out;

      pre {
        width: 100%;
        height: auto;
        min-height: 61px;
        box-sizing: border-box;
        margin: 0;
        padding: 23px 15px 15px 15px;
        font-size: 15px;

        code {
          font-size: 15px;
        }
      }
    }

    &__edit-card-title {
      position: absolute;
      inset: 0;
      box-sizing: border-box;
      width: 100%;
      margin: 0;
      padding: 23px 15px 15px 15px;
      border: 0;
      border-radius: inherit;
      outline: none;
      background: transparent;
      color: transparent;
      -webkit-text-fill-color: transparent;
      caret-color: #ccc;
      overflow: auto;
      font-family: Consolas, Monaco, 'Andale Mono', 'Ubuntu Mono', monospace;
      font-size: 15px;
      font-weight: normal;
      line-height: 1.5;
      text-align: left;
      white-space: pre;
      word-spacing: normal;
      word-break: normal;
      overflow-wrap: normal;
    }

    &__edit-card-editor {
      position: relative;
      min-height: 75px;
      border-top: none;
      border-radius: 0 0 5px 5px;
      transition: 0.25s ease-in-out;

      pre {
        width: 100%;
        height: auto;
        min-height: 75px;
        max-height: 350px;
        box-sizing: border-box;
        margin: 0;
        transition: 0.25s ease-in-out;
      }
    }

    &__edit-card-content {
      position: absolute;
      inset: 0;
      box-sizing: border-box;
      width: 100%;
      margin: 0;
      padding: 1em;
      border: 0;
      border-radius: inherit;
      outline: none;
      background: transparent;
      color: transparent;
      -webkit-text-fill-color: transparent;
      caret-color: #ccc;
      resize: none;
      overflow: auto;
      scrollbar-width: thin;
      font-family: Consolas, Monaco, 'Andale Mono', 'Ubuntu Mono', monospace;
      font-size: 12px;
      font-weight: normal;
      line-height: 1.5;
      text-align: left;
      white-space: pre;
      word-spacing: normal;
      word-break: normal;
      overflow-wrap: normal;
      tab-size: 4;
    }

    &__edit-card-label {
      top: 60px !important;
      left: 7.5px !important;
    }

    &__card-actions {
      position: absolute;
      z-index: 2;
      top: 0;
      right: 0;
      display: flex;
      gap: 2px;
      background-color: #2d2d2d;
    }

    &__remove-card,
    &__move-up-card,
    &__move-down-card {
      display: inline-flex;
      position: static;
      flex: 0 0 23px;
      align-items: center;
      justify-content: center;
      height: 23px !important;
      width: 23px;
      padding: 0;
      border: 0;
      color: #ccc;
      background: transparent;
      line-height: 1;
      transition: 0.25s ease-in-out;
      cursor: pointer;

      &:hover {
        color: #fff;
        background-color: rgba(66, 184, 131, 0.2);
      }

      &:focus-visible {
        outline: 2px solid #42b883;
        outline-offset: 1px;
      }
    }

    &__remove-card {
      color: #d98585;

      svg {
        width: 14px;
        height: 14px;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.5;
        stroke-linecap: round;
        stroke-linejoin: round;
      }

      &:hover {
        color: #fff;
        background-color: rgb(165, 2, 2);
      }
    }

    &__title-wrapper,
    &__edit-card-wrapper,
    &__language-wrapper {
      display: flex;
      width: auto;
      position: relative;

      label {
            position: absolute;
            top: 2.5px;
            left: 7.5px;
            font-size: 12px;
            color: #35495e;
            transition: 0.25s ease-in-out;
            opacity: 0.5;  }

      &:focus-within {
        &::after {
          width: calc(100% - 10px)
        }

        label {
              top: 2px;
              left: 5px;
              font-size: 10px;
              color: #42b883;
              opacity: 1;    }
      }

      &::after {
        position: absolute;
        bottom: 35px;
        left: 0;
        display: block;
        width: 0;
        height: 3px;
        background-color: #42b883;
        content: '';
        transition: 0.15s ease-in-out;
      }
    }


    &__language-wrapper {
      label {
        left: 17.5px;
      }

      &::after {
        left: 10px;
      }

      &:focus-within {
        label {
          left: 15px;
        }

        &::after {
          width: calc(100% - 20px);
          left: 10px;
        }
      }
    }

    &__edit-card-wrapper {
      flex-direction: column;
      margin-bottom: 35px;

      label {
        top: 5px;
        left: 29px;
      }

      &:focus-within {
        label {
          top: 3.5px;
          left: 23px;
        }

        .update__edit-card-label {
          top: 50px !important;
          left: 5px !important;
        }

        .update__edit-card-editor {
          pre {
            min-height: 300px;
          }
        }
      }
    }

    &__add {
      width: 50px;
      margin: 25px auto;
    }

    &__save {
      margin: 25px auto;
    }
  }
</style>
