<div class="about">
  <p>
    <span class="highlight">Hello! I'm Marek</span>, a software engineer with more than five years
    of professional experience working on big-size projects, based in Japan.
  </p>
  <p>
    I am currently working as a <span style="color: #42b883; font-weight: 400"
      >Senior Software Engineer</span
    >, leading a small team.
  </p>
  <p>
    I specialize in broad-spectrum software engineering. Always eager to learn new technologies, I
    also enjoy coding for fun after work.
  </p>
  <p>
    Recently I'm focusing on <span style="color: #42b883; font-weight: 400"
      >experimenting with different AI setups</span
    >, I want to (finally) fully
    <span style="color: #42b883; font-weight: 400">cover this site with tests</span>, and I'm
    thinking (dreaming?) of
    <span style="color: #42b883; font-weight: 400">creating my own programming language</span> (to better
    understand how this is all working).
  </p>
  <div class="about__border"></div>
  <p>
    <span class="highlight">This site</span> serves as my playground for learning and testing different
    technologies.
  </p>
  <p>It has been rewritten a couple of times over the past few years.</p>
  <p>
    Currently, it’s built with <span style="color: #EC4D29; font-weight: 400">Svelte</span>
    (front-end), <span style="color: #4B8BBE; font-weight: 400">Python</span> with the FastAPI
    framework (back-end - currently most of server features are under feature flag),
    <span style="color: #4DB33B; font-weight: 400">MongoDB</span>
    as the database, and <span style="color: #FF6600; font-weight: 400">RabbitMQ</span> to handle
    async operations.<br /> Additionally, it's containerized with
    <span style="color: #0DB7ED; font-weight: 400">Docker</span>, tested with
    <span style="color: #FFE873; font-weight: 400">pytest</span>, and deployed with
    <span style="color: #C9C3E6; font-weight: 400">Heroku</span>.
  </p>
  <p style="margin-top: 50px;"><span class="highlight">Previously built with:</span></p>
  <ul class="about__timeline">
    <li class="about__timeline-item">
      <span style="color: #00749C; font-weight: 400">WordPress</span> (theme from scratch) +
      <span style="color: #F29111; font-weight: 400">MySQL</span>
    </li>
    <li class="about__timeline-item">
      <span style="color: #42b883; font-weight: 400">Vue</span> +
      <span style="color: #00749C; font-weight: 400">WordPress</span>
      (RestAPI) + <span style="color: #F29111; font-weight: 400">MySQL</span>
    </li>
    <li class="about__timeline-item">
      <span style="color: #61DBFB; font-weight: 400">React</span> +
      <span style="color: #00749C; font-weight: 400">WordPress</span>
      (RestAPI) + <span style="color: #F29111; font-weight: 400">MySQL</span>
    </li>
    <li class="about__timeline-item">
      <span style="color: #61DBFB; font-weight: 400">React</span> +
      <span style="color: #4B8BBE; font-weight: 400">Python</span>
      + <span style="color: #4DB33B; font-weight: 400">MongoDB</span>
    </li>
  </ul>
</div>

<style lang="scss">
  .about {
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100%;
    max-width: 1200px;
    margin: 10px;

    @media (min-width: 600px) {
      margin: 50px auto;
    }

    p {
      font-size: 20px;
      font-weight: 300;
      color: #fff;
      margin-bottom: 10px;
      text-align: center;

      .highlight {
        font-size: 30px;
        color: #42b883;
      }
    }

    &__border {
      display: block;
      height: 1px;
      width: 80%;
      margin: 40px 0px 20px 0px;
      border-bottom: 1px solid #42b883;
    }

    &__timeline {
      display: flex;
      flex-direction: column-reverse;
      list-style: none;
      counter-reset: list-number;
      padding: 0px;

      position: relative;

      @media (min-width: 600px) {
        margin-left: 35px;
      }

      &::after {
        content: '';
        display: none;
        height: 150px;
        width: 2px;
        background-color: #42b883;
        position: absolute;
        top: 15px;
        left: 12.5px;

        @media (min-width: 500px) {
          display: block;
        }
      }

      &-item {
        counter-increment: list-number;
        font-size: 20px;
        font-weight: 300;
        color: #fff;
        margin-bottom: 25px;
        z-index: 100;
        padding-left: 30px;
        font-size: 16px;

        @media (min-width: 500px) {
          font-size: 20px;
        }

        &:before {
          content: counter(list-number);
          display: inline-block;
          font-size: 18px;
          font-weight: 300;
          line-height: 24px;
          height: 26px;
          width: 26px;
          text-align: center;
          margin-right: 45px;
          background-color: #42b883;
          border-radius: 50%;
          margin-left: -30px;
        }
      }
    }
  }
</style>
